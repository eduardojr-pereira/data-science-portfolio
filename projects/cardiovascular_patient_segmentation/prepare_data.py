"""UCI Heart Disease: source-specific acquisition and loss-aware harmonization.
No I/O on import. No fitting, clustering, publication or clinical inference.
"""
from collections import Counter, defaultdict
from dataclasses import replace
from decimal import Decimal, InvalidOperation
from hashlib import sha256
from pathlib import PurePosixPath
from urllib.parse import urlsplit
import csv
import io
import re
import stat
import zipfile

SOURCE = 'https://archive.ics.uci.edu/static/public/45/heart%2Bdisease.zip'
LANDING = 'https://archive.ics.uci.edu/dataset/45/heart+disease'
TERMS = 'https://creativecommons.org/licenses/by/4.0/'
ATTRIBUTION = ('Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1989). '
               'Heart Disease [Dataset]. UCI Machine Learning Repository. '
               'https://doi.org/10.24432/C52P4X')
CENTERS = {'cleveland':'processed.cleveland.data', 'hungary':'processed.hungarian.data',
           'switzerland':'processed.switzerland.data', 'va_long_beach':'processed.va.data'}
DOC = 'heart-disease.names'
FEATURES = ('age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal')
COLUMNS = (*FEATURES,'num')
DOMAINS = {'sex':{0,1},'cp':{1,2,3,4},'fbs':{0,1},'restecg':{0,1,2},'exang':{0,1},
           'slope':{1,2,3},'ca':{0,1,2,3},'thal':{3,6,7},'num':{0,1,2,3,4}}
POSITIVE = {'age','trestbps','chol','thalach'}
SCHEMA = {
    'age':{'type':'numeric','unit':'years'}, 'sex':{'type':'categorical','codes':{'0':'female','1':'male'}},
    'cp':{'type':'categorical','codes':{'1':'typical angina','2':'atypical angina','3':'non-anginal pain','4':'asymptomatic'}},
    'trestbps':{'type':'numeric','unit':'mm Hg'},'chol':{'type':'numeric','unit':'mg/dL'},
    'fbs':{'type':'categorical','codes':{'0':'false','1':'true'},'definition':'fasting blood sugar >120 mg/dL'},
    'restecg':{'type':'categorical','codes':{'0':'normal','1':'ST-T abnormality','2':'probable or definite left ventricular hypertrophy'}},
    'thalach':{'type':'numeric','unit':'beats/min'},'exang':{'type':'categorical','codes':{'0':'no','1':'yes'}},
    'oldpeak':{'type':'numeric','definition':'exercise-related ST depression relative to rest; signed values retained'},
    'slope':{'type':'ordinal','codes':{'1':'upsloping','2':'flat','3':'downsloping'}},
    'ca':{'type':'count','domain':[0,1,2,3]},'thal':{'type':'categorical','codes':{'3':'normal','6':'fixed defect','7':'reversible defect'}}}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def fingerprint(data):
    return {'sha256':sha256(data).hexdigest(),'size_bytes':len(data)}


def selected_members(archive):
    """Inspect every ZIP entry; read only the four processed files and source description."""
    required = set(CENTERS.values()) | {DOC}
    inventory, selected, seen, total = [], {}, set(), 0
    with zipfile.ZipFile(archive) as z:
        infos = z.infolist()
        require(0 < len(infos) <= 128,'ZIP member count outside bound')
        for info in infos:
            name = info.filename
            normalized = name.rstrip('/')
            parts = PurePosixPath(normalized).parts
            require(name == info.orig_filename and normalized and '\\' not in name and ':' not in name and '\x00' not in name
                    and not name.startswith('/') and all(p not in ('','.','..') for p in normalized.split('/'))
                    and all(p not in ('.','..') for p in parts), 'Unsafe ZIP path')
            require(normalized.casefold() not in seen, 'Duplicate or case-colliding ZIP member')
            seen.add(normalized.casefold())
            mode = stat.S_IFMT(info.external_attr >> 16)
            require(mode in (0,stat.S_IFREG,stat.S_IFDIR) and (mode != stat.S_IFDIR or info.is_dir())
                    and (mode != stat.S_IFREG or not info.is_dir()),'Unsupported ZIP member type')
            require(not info.flag_bits & 1 and info.compress_type in (zipfile.ZIP_STORED,zipfile.ZIP_DEFLATED), 'Unsupported ZIP encryption/compression')
            require(0 <= info.file_size <= 2*1024*1024,'ZIP member size outside bound')
            total += info.file_size
            require(total <= 8*1024*1024,'ZIP total size outside bound')
            inventory.append({'path':name,'size_bytes':info.file_size,'compressed_bytes':info.compress_size,'directory':info.is_dir(),'selected':False})
            if PurePosixPath(normalized).name in required:
                key = PurePosixPath(normalized).name
                require(not info.is_dir() and key not in selected and info.file_size > 0,'Ambiguous/empty required ZIP member')
                with z.open(info) as stream:
                    data = stream.read(info.file_size+1)
                require(len(data)==info.file_size,'ZIP size mismatch')
                selected[key] = data
                inventory[-1]['selected'] = True
                inventory[-1]['sha256'] = fingerprint(data)['sha256']
        require(set(selected)==required,'Required ZIP members missing: '+str(sorted(required-set(selected))))
    return selected, inventory


def doc_contract(data):
    doc = data.decode('ascii')
    flat = ' '.join(doc.lower().split())
    require('heart disease databases' in flat and 'missing attribute values' in flat and '-9.0' in flat,'Documentation contract mismatch')
    expected_order = [(3,'age'),(4,'sex'),(9,'cp'),(10,'trestbps'),(12,'chol'),(16,'fbs'),(19,'restecg'),(32,'thalach'),(38,'exang'),(40,'oldpeak'),(41,'slope'),(44,'ca'),(51,'thal'),(58,'num')]
    positions=[]
    for index,(raw,field) in enumerate(expected_order,1):
        marker = re.search(rf'\b{index}\.\s*#{raw}\s*\({field}\)',doc,re.I)
        require(marker is not None, 'Documentation missing field: '+field)
        positions.append(marker.start())
    require(positions==sorted(positions),'Documented column order mismatch')
    for heading in (r'5\.\s*Number of Instances:', r'6\.\s*Number of Attributes', r'10\.\s*Class Distribution:'):
        require(re.search(heading, doc, re.I) is not None, 'Missing documentation heading')
    counts, classes = {}, {}
    labels={'cleveland':'Cleveland','hungary':'Hungarian','switzerland':'Switzerland','va_long_beach':'Long Beach VA'}
    row_section = re.split(r'5\.\s*Number of Instances:',doc,flags=re.I)[-1].split('6. Number of Attributes')[0]
    class_section = re.split(r'10\.\s*Class Distribution:',doc,flags=re.I)[-1]
    for center,label in labels.items():
        m=re.search(rf'^\s*{re.escape(label)}:\s*(\d+)\s*$',row_section,re.M)
        require(m is not None,'Missing documented count: '+center)
        counts[center]=int(m.group(1))
        c=re.search(rf'^\s*{re.escape(label)}:\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$',class_section,re.M)
        require(c is not None,'Missing documented class distribution: '+center)
        v=list(map(int,c.groups())); require(sum(v[:5])==v[5]==counts[center],'Inconsistent source documentation')
        classes[center]=dict(zip(map(str,range(5)),v[:5]))
    return counts,classes


def canonical(token, field):
    """Return normalized token and reason; exact source bytes remain in the snapshot."""
    token=token.strip()
    if token in ('?',''):
        return '', 'question_mark' if token=='?' else 'empty_token'
    require(len(token)<=40 and re.fullmatch(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)',token) is not None,'Unexpected numeric token in '+field)
    try: v=Decimal(token)
    except InvalidOperation as exc: raise ValueError('Invalid numeric token in '+field) from exc
    require(v.is_finite(),'Non-finite value in '+field)
    if v == -9:
        return '', 'documented_minus_nine'
    if field in DOMAINS and v not in DOMAINS[field]:
        return '', 'outside_documented_domain'
    if field in POSITIVE and v <= 0:
        return '', 'nonpositive_measurement'
    # Never erase negative oldpeak values other than the documented -9 sentinel.
    normalized=format(v,'f') if v else '0'
    if '.' in normalized: normalized=normalized.rstrip('0').rstrip('.')
    return normalized,None


def csv_bytes(header, rows):
    out=io.StringIO(newline=''); w=csv.writer(out,lineterminator='\n'); w.writerow(header); w.writerows(rows)
    return out.getvalue().encode('ascii')


def harmonize(selected):
    counts, classes=doc_contract(selected[DOC]); features, observations = [], []
    profiles=defaultdict(list); raw_profiles=defaultdict(list); full_raw=defaultdict(list)
    center_quality={}; pooled_missing=Counter(); pooled_reasons=Counter(); label_discrepancies={}
    for center,member in CENTERS.items():
        data=selected[member].decode('ascii'); rows=0; classes_observed=Counter(); missing=Counter(); reasons=defaultdict(Counter); unknown=defaultdict(Counter); raw_zero=Counter(); values=defaultdict(set); available=Counter(); blanks=0
        for line_no,line in enumerate(data.splitlines(),1):
            if not line.strip():
                blanks+=1; continue
            row=next(csv.reader([line],strict=True)); require(len(row)==14, f'{center}: invalid column count on line {line_no}')
            raw=tuple(x.strip() for x in row); normalized=[]
            for field,token in zip(COLUMNS,raw):
                val,reason=canonical(token,field); normalized.append(val)
                if reason:
                    missing[field]+=1; reasons[field][reason]+=1; pooled_missing[field]+=1; pooled_reasons[reason]+=1
                    if reason=='outside_documented_domain': unknown[field][token]+=1
                else:
                    values[field].add(val); available[field]+=1
                if re.fullmatch(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)',token) and Decimal(token)==0: raw_zero[field]+=1
            *x,num=normalized; require(num!='' and num in {'0','1','2','3','4'},f'{center}: invalid/missing outcome on line {line_no}')
            presence=str(int(num!='0')); classes_observed[num]+=1; rows+=1
            key=len(features)+1; features.append(tuple(x)); observations.append((key,center,member,line_no,num,presence))
            profiles[tuple(x)].append((center,num,presence)); raw_profiles[raw[:-1]].append((center,num,presence)); full_raw[raw].append(center)
        require(rows==counts[center],f'{center}: observed {rows}, documented {counts[center]}')
        observed={k:classes_observed[k] for k in map(str,range(5))}
        if observed!=classes[center]: label_discrepancies[center]={'documented':classes[center],'processed_observed':observed}
        center_quality[center]={'source_file':member,'rows':rows,'blank_lines_skipped':blanks,'observed_num':observed,
            'documented_num':classes[center],'disease_presence':{'0':observed['0'],'1':rows-observed['0']},
            'missing':{f:missing[f] for f in COLUMNS},'observed':{f:available[f] for f in COLUMNS},
            'coverage':{f:round(available[f]/rows,8) for f in COLUMNS},'missing_reasons':{f:dict(reasons[f]) for f in COLUMNS},
            'unexpected_domain_tokens':{f:dict(c) for f,c in unknown.items()},'raw_zero_counts':dict(raw_zero),
            'distinct_observed':{f:len(values[f]) for f in COLUMNS},
            'numeric_ranges':{f:[str(min(map(Decimal,values[f]))),str(max(map(Decimal,values[f])))] if values[f] else None for f in FEATURES if f not in DOMAINS}}
    def repeats(groups):
        r=[g for g in groups.values() if len(g)>1]
        return {'unique_vectors':len(groups),'repeated_groups':len(r),'rows_in_repeated_groups':sum(map(len,r)),
                'excess_if_collapsed':sum(len(g)-1 for g in r),'cross_center_groups':sum(len({v[0] for v in g})>1 for g in r),
                'conflicting_num_groups':sum(len({v[1] for v in g})>1 for g in r),
                'conflicting_binary_groups':sum(len({v[2] for v in g})>1 for g in r)}
    full_repeats=[g for g in full_raw.values() if len(g)>1]
    coverage={f:min(q['coverage'][f] for q in center_quality.values()) for f in FEATURES}
    quality={'rows':len(features),'documented_rows':counts,'centers':center_quality,'predictor_schema':SCHEMA,
        'pooled_missing':{f:pooled_missing[f] for f in COLUMNS},'pooled_missing_reasons':dict(pooled_reasons),
        'minimum_center_coverage':coverage,'coverage_sensitivity_candidates':{str(t):[f for f in FEATURES if coverage[f]>=t] for t in (.5,.7,.8,.9,1.0)},
        'raw_token_profile_duplicates':repeats(raw_profiles),'harmonized_profile_duplicates':repeats(profiles),
        'raw_full_row_repeated_groups':len(full_repeats),'raw_full_row_repeated_rows':sum(map(len,full_repeats)),
        'documented_vs_processed_num_discrepancies':label_discrepancies,
        'rows_removed':0,'imputation_fitted':False,'scaling_fitted':False,'clustering_executed':False,
        'feature_selection_finalized':False,'feature_columns':list(FEATURES),'metadata_columns':['row_position','center','source_member','source_line','num','disease_present'],
        'alignment':'1-based physical data row position in features.csv corresponds to row_position in observations.csv',
        'limitations':['Historical referred clinical cohorts; not population prevalence or clinical validation.',
            'Missingness differs by center; zero is treated as unavailable only for positive physiological measurements; exact originals remain in snapshot.',
            'Codes outside documented feature domains are flagged and blanked, never silently coerced; review before scientific execution.',
            'Outcome grade distributions may differ between documentation and processed files; num is kept as observed, binary presence is post-hoc only.',
            'Repeated vectors are not established patient identities. All records retained; center and outcome excluded from features.',
            'Coverage thresholds are diagnostics, not an approved feature subset. Center effects and missingness require later scientific review.']}
    return {'features.csv':csv_bytes(FEATURES,features),'observations.csv':csv_bytes(quality['metadata_columns'],observations)},quality


def prepare(root, acquire, Resource, verify_snapshot, pin=None):
    resource=Resource('uci','heart-disease-1988-archive','heart_disease_zip',SOURCE,'heart-disease.zip',TERMS,ATTRIBUTION,2*1024*1024,expected_sha256=pin)
    path=acquire(resource,root/'snapshots',timeout=30,attempts=3)
    receipt=verify_snapshot(path,resource)
    require(urlsplit(receipt['resolved_url']).hostname=='archive.ics.uci.edu','Unexpected final source host')
    # A first observed digest is pinned only for this inspection/candidate, not an official source checksum.
    pinned=replace(resource,expected_sha256=receipt['sha256'])
    verify_snapshot(path,pinned)
    print('SNAPSHOT_SHA256:',receipt['sha256'],flush=True)
    print('SNAPSHOT_PATH:',path,flush=True)
    selected,inventory=selected_members(path/resource.filename)
    data,quality=harmonize(selected)
    return data,quality,{'path':str(path),'receipt':receipt,'receipt_sha256':fingerprint((path/'receipt.json').read_bytes())['sha256'],'members':inventory,
                        'selected_members':{name:fingerprint(blob) for name,blob in selected.items()}}
