"""Responsibility: Reconstruct the NHANES intermediate dataset from pinned private snapshots.
Boundaries: No implicit download, fitting, or export; no publication of records.
"""
import hashlib
from pathlib import Path
import pandas as pd
import numpy as np

ZERO_ARTIFACT = 5.397605346934028e-79

BASE_URL = 'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/'

TERMS = 'https://www.cdc.gov/nchs/policy/data-user-agreement.html'

ATTRIBUTION = 'CDC/NCHS, National Health and Nutrition Examination Survey, August 2021-August 2023.'

MODULES = {
    'DEMO_L': (11933, ('SDDSRVYR','RIDSTATR','RIAGENDR','RIDAGEYR','RIDRETH3','DMDEDUC2','INDFMPIR','RIDEXPRG','WTINT2YR','WTMEC2YR','SDMVSTRA','SDMVPSU')),
    'DIQ_L': (11744, ('DIQ010',)),
    'BMX_L': (8860, ('BMDSTATS','BMXBMI','BMXWAIST','BMXWT','BMXHT','BMIWT','BMIHT','BMIWAIST')),
    'BPXO_L': (7801, ('BPXOSY1','BPXOSY2','BPXOSY3','BPXODI1','BPXODI2','BPXODI3')),
    'SMQ_L': (9015, ('SMQ020','SMQ040')),
    'GHB_L': (7199, ('WTPH2YR','LBXGH')),
    'GLU_L': (3996, ('WTSAF2YR','LBXGLU','LBDGLUSI')),
}

CODES = {'DIQ010': (1,2,3,7,9), 'SMQ020': (1,2,7,9), 'SMQ040': (1,2,3,7,9),
         'DMDEDUC2': (1,2,3,4,5,7,9), 'RIDEXPRG': (1,2,3), 'RIDSTATR': (1,2),
         'RIAGENDR': (1,2), 'BMDSTATS': (1,2,3,4)}

WEIGHTS = ('WTINT2YR','WTMEC2YR','WTPH2YR','WTSAF2YR')

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def normalize_raw_zero(values, raw_zero, np):
    """Only fix exact decoder artifacts supported by all-zero XPORT field bytes."""
    artifact = values == ZERO_ARTIFACT
    require(not np.any(artifact & ~raw_zero), 'Unverified XPORT minimum-value artifact')
    require(np.all((values[raw_zero] == 0) | artifact[raw_zero]), 'Unexpected decoding of raw zero')
    require(not np.any((values == 0) & ~raw_zero), 'Unexpected zero encoding; inspect before accepting')
    corrected = values.copy()
    corrected[raw_zero] = 0.0
    return corrected, int(np.sum(artifact & raw_zero)), int(np.sum(raw_zero))

def read_xport(path, module, pd, np):
    # Obtain observation layout from the installed reader; independently inspect raw field bytes.
    with pd.read_sas(path, format='xport', encoding='utf-8', iterator=True) as reader:
        fields = reader.fields
        names = list(reader.columns)
        start, width, rows = reader.record_start, reader.record_length, reader.nobs
        require(rows == MODULES[module][0], 'Unexpected XPORT observation count')
        require(len(fields)==len(names) and width==sum(f['field_length'] for f in fields), 'Unsupported XPORT layout')
        frame = reader.read()
    require(list(frame.columns)==names and len(frame)==rows, 'XPORT layout/frame mismatch')
    with path.open('rb') as stream:
        stream.seek(start)
        payload = stream.read(rows*width)
    require(len(payload)==rows*width, 'Truncated XPORT observations')
    raw = np.frombuffer(payload,dtype=np.uint8).reshape(rows,width)
    evidence = {}
    offset = 0
    for name, field in zip(names, fields):
        length = field['field_length']
        require(field['name'].decode().strip()==name and length>0, 'Unexpected XPORT field metadata')
        if field['ntype']=='numeric':
            require(2<=length<=8, 'Unsupported numeric field length')
            raw_zero = (raw[:,offset:offset+length]==0).all(axis=1)
            values = frame[name].to_numpy(copy=True)
            fixed, changed, zeros = normalize_raw_zero(values,raw_zero,np)
            frame[name] = fixed
            evidence[name] = {'raw_zero_count':zeros,'decoder_artifacts_corrected':changed}
        offset += length
    require(offset==width, 'XPORT observation width mismatch')
    return frame,evidence

def engineer(frames, pd, np):
    inventories = {}
    for module,(expected,fields) in MODULES.items():
        frame = frames[module]
        require(len(frame)==expected, f'Codebook row-count mismatch: {module}')
        require(frame.columns.is_unique and set(('SEQN',*fields))<=set(frame.columns),f'Schema mismatch: {module}')
        keys = frame['SEQN']
        require(keys.notna().all() and keys.is_unique and np.isfinite(keys).all() and (keys==keys.round()).all(),f'Invalid SEQN: {module}')
        frame['SEQN'] = keys.astype('int64')
        selected = frame.loc[:,['SEQN',*fields]]
        for col in fields:
            require(pd.api.types.is_numeric_dtype(selected[col]) and np.isfinite(selected[col].dropna()).all(),f'Non-numeric or infinite: {module}/{col}')
        inventories[module] = {'rows':len(frame),'columns':list(frame.columns),'selected':list(selected.columns),
                               'missing_selected':{c:int(selected[c].isna().sum()) for c in fields},'unique_seqn':True}
    full = frames['DEMO_L'].loc[:,['SEQN',*MODULES['DEMO_L'][1]]].copy()
    require(full['SDDSRVYR'].eq(12).all(), 'Wrong NHANES cycle')
    require(full['RIDAGEYR'].notna().all() and full['RIDAGEYR'].between(0,80).all(),'Invalid released age')
    require(full[['SDMVSTRA','SDMVPSU']].notna().all().all(),'Missing design key')
    for module,(_,fields) in MODULES.items():
        if module=='DEMO_L':
            continue
        other = frames[module].loc[:,['SEQN',*fields]]
        require(other['SEQN'].isin(full['SEQN']).all(),f'Orphan SEQN: {module}')
        require(not set(fields).intersection(full.columns),f'Duplicate merge columns: {module}')
        flag = 'in_'+module.lower()
        full = full.merge(other,how='left',on='SEQN',validate='one_to_one',indicator=True,sort=False)
        full[flag] = full.pop('_merge').eq('both')
        require(len(full)==MODULES['DEMO_L'][0] and full['SEQN'].is_unique and int(full[flag].sum())==len(other),f'Merge cardinality mismatch: {module}')
    for col,allowed in CODES.items():
        require(full[col].dropna().isin(allowed).all(),f'Unexpected documented category: {col}')
    for col in WEIGHTS:
        require(full[col].dropna().ge(0).all(),f'Negative weight: {col}')
    require(full['WTINT2YR'].gt(0).all() and full['WTMEC2YR'].notna().all(),'Invalid interview/MEC weights')
    require(full['WTMEC2YR'].gt(0).eq(full['RIDSTATR'].eq(2)).all(),'MEC eligibility disagreement')
    require(int(full['WTMEC2YR'].eq(0).sum())==3073 and int(full['WTMEC2YR'].gt(0).sum())==8860, 'MEC codebook counts mismatch')
    require(int(full['RIDSTATR'].eq(1).sum())==3073 and int(full['RIDSTATR'].eq(2).sum())==8860, 'Interview/exam codebook counts mismatch')
    full['adult_domain'] = full['RIDAGEYR'].ge(20)
    for col in WEIGHTS:
        full['positive_'+col.lower()] = full[col].gt(0)
    # Do not collapse coded missing, borderline diabetes or structurally skipped responses yet.
    adults = full.loc[full['adult_domain']]
    summary = {'rows_full':len(full),'rows_adult':len(adults),'columns':list(full.columns),
               'modules':inventories,'missing_adult':{c:int(adults[c].isna().sum()) for c in full.columns if c!='SEQN'},
               'coded_categories_adult':{c:{str(int(k)):int(v) for k,v in adults[c].value_counts().items()} for c in CODES},
               'weights':{c:{'positive_full':int(full[c].gt(0).sum()),'zero_full':int(full[c].eq(0).sum()),
                             'missing_full':int(full[c].isna().sum()),'positive_adult':int(adults[c].gt(0).sum())} for c in WEIGHTS},
               'design':{'strata_full':int(full.SDMVSTRA.nunique()),'nested_psu_full':len(full[['SDMVSTRA','SDMVPSU']].drop_duplicates()),
                         'strata_adult':int(adults.SDMVSTRA.nunique()),'nested_psu_adult':len(adults[['SDMVSTRA','SDMVPSU']].drop_duplicates())},
               'lab_availability_adult':{'hba1c_positive_weight':int((adults.LBXGH.gt(0)&adults.WTPH2YR.gt(0)).sum()),
                                         'fasting_glucose_positive_weight':int((adults.LBXGLU.notna()&adults.WTSAF2YR.gt(0)).sum())},
               'removed_rows':0,'imputation':False,'target_defined':False}
    return full,summary

PINS = {'DEMO_L_xpt': 'ca4374a158b493b8b0163e1388da21d57a18d1b9cecff2aa4e2fa2bec494fe23', 'DEMO_L_codebook': 'd85d99207a3f03345f1f16223537005bc85b9ea3a67e84c8f0543aaf89d43975', 'DIQ_L_xpt': '9535a023673ae869afae19d842d8679e06f6a464606ac15900686b41ef05090f', 'DIQ_L_codebook': 'cfc823723f5e37039b39108a614513d6c1f210f30f885a45d6a4ea07a718896a', 'BMX_L_xpt': '44440c416d9ad709e8b1708a5975378ab4d5b18edc39eb5015c2ae7186500170', 'BMX_L_codebook': '1d10934773f995bf994cca2f3e1de1e7bd2901f79c519b3faa88c1e3d4eaa18c', 'BPXO_L_xpt': '189aa9bed689d2c69cf8d780b01de85073276fea5694dd52cdf696229f9054a6', 'BPXO_L_codebook': '9f0f7db59f1df6a0ba546aa92a5414810cc367d7015625578cf8d5a98df8b949', 'SMQ_L_xpt': 'abbefebfa5585b1e19c079fa14be20c113a4649318070197214b258d05b93c50', 'SMQ_L_codebook': 'ed1178c439a311cd6b866e9061c51abbbef6403a4239844a7a81075f2f3a850d', 'GHB_L_xpt': '67aee0353160e2392dc0a33bece99b90764a630c76d82415ac4639105ad9dd03', 'GHB_L_codebook': 'c65e1cec9596ff6b6db9719278400b82e25f30416653adc54ecf2c5cf96ccd53', 'GLU_L_xpt': '70f773ab37e3d8485341f32137e280e05b9279e5fe9b6f0362e4052d8fe9a201', 'GLU_L_codebook': '737169f95a63beb8fb4c7f44c596b31f2c6b0229637c1993d1d9ce2c0874c138'}

def reconstruct(snapshot_root):
    """Use the Portfolio acquisition foundation; only verified offline snapshots."""
    from data_acquisition import Resource, verify_snapshot
    frames = {}
    for module in MODULES:
        for suffix, key in [('.xpt', '_xpt'), ('.htm', '_codebook')]:
            filename = module + suffix
            pin = PINS[module + key]
            resource = Resource('nhanes', '2021-2023', module.lower()+key,
                                BASE_URL+filename, filename, TERMS, ATTRIBUTION,
                                16*1024*1024, expected_sha256=pin)
            path = Path(snapshot_root)/resource.source_id/resource.release/resource.resource_id/pin
            verify_snapshot(path, resource)
            if suffix == '.xpt':
                frames[module], _ = read_xport(path/filename, module, pd, np)
    return engineer(frames, pd, np)
