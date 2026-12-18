"""Acquire and validate WDBC; prepare lossless analytical input without fitting models."""
import csv
from collections import Counter, defaultdict
from dataclasses import replace
from decimal import Decimal, InvalidOperation
from hashlib import sha256
import io
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

BASE_URL = 'https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/'
TERMS = 'https://creativecommons.org/licenses/by/4.0/'
ATTRIBUTION = ('Wolberg, W., Mangasarian, O., Street, N., & Street, W. (1993). '
               'Breast Cancer Wisconsin (Diagnostic) [Dataset]. UCI Machine Learning Repository. '
               'https://doi.org/10.24432/C5DW2B')
FEATURES = tuple(f'{name}_{suffix}' for suffix in ('mean','se','worst') for name in (
    'radius','texture','perimeter','area','smoothness','compactness','concavity',
    'concave_points','symmetry','fractal_dimension'))
EXPECTED = {'B':357,'M':212}


def digest(data):
    return sha256(data).hexdigest()


def validate(data, names):
    doc = ' '.join(names.decode('ascii').lower().split())
    for marker in ('wisconsin diagnostic breast cancer', 'number of instances: 569',
                   'number of attributes: 32', 'missing attribute values: none',
                   '357 benign, 212 malignant', 'field 3 is mean radius',
                   'field 13 is radius se', 'field 23 is worst radius'):
        if marker not in doc:
            raise ValueError(f'Metadata contract mismatch: {marker}')
    rows = list(csv.reader(io.StringIO(data.decode('ascii')), strict=True))
    if len(rows) != 569:
        raise ValueError('Unexpected row count')
    ids = set()
    labels = Counter()
    groups = defaultdict(Counter)
    columns = [set() for _ in FEATURES]
    output = io.StringIO(newline='')
    writer = csv.writer(output, lineterminator='\n')
    writer.writerow([*FEATURES, 'diagnosis_malignant'])
    for n,row in enumerate(rows,1):
        if len(row) != 32:
            raise ValueError(f'Unexpected field count at row {n}')
        identifier, label, *values = row
        if not re.fullmatch(r'[0-9]+',identifier) or int(identifier) <= 0 or int(identifier) in ids:
            raise ValueError(f'Invalid or duplicate ID at row {n}')
        ids.add(int(identifier))
        if label not in EXPECTED:
            raise ValueError(f'Unexpected target at row {n}')
        labels[label] += 1
        if any('_' in v for v in values):
            raise ValueError(f'Invalid decimal field at row {n}')
        try:
            numeric = tuple(Decimal(v) for v in values)
        except InvalidOperation as exc:
            raise ValueError(f'Invalid numeric field at row {n}') from exc
        if any(not v.is_finite() or v < 0 for v in numeric):
            raise ValueError(f'Non-finite or negative predictor at row {n}')
        for col,v in zip(columns,numeric):
            col.add(v)
        groups[numeric][label] += 1
        writer.writerow([*values, int(label == 'M')])
    if dict(labels) != EXPECTED:
        raise ValueError('Class counts differ from official metadata')
    repeated = [g for g in groups.values() if sum(g.values()) > 1]
    return output.getvalue().encode('ascii'), {
        'rows':len(rows),'raw_columns':32,'analytical_columns':31,'predictors':list(FEATURES),
        'target':'diagnosis_malignant','target_mapping':{'B':0,'M':1},'class_counts':dict(labels),
        'unique_ids':len(ids),'id_excluded':True,'missing_or_nonfinite':0,
        'constant_features':[name for name,vals in zip(FEATURES,columns) if len(vals)==1],
        'unique_feature_vectors':len(groups),'repeated_feature_groups':len(repeated),
        'rows_in_repeated_groups':sum(sum(g.values()) for g in repeated),
        'conflicting_label_groups':sum(len(g)>1 for g in repeated),
        'row_order_preserved':True,'rows_removed':0,'numeric_text_preserved':True,
        'preprocessing_fitted':False,'partition_created':False,
    }


def prepare(root, acquire, Resource, verify_snapshot):
    resources = [Resource('uci','wdbc-legacy','wdbc_data',BASE_URL+'wdbc.data','wdbc.data',TERMS,ATTRIBUTION,1024*1024),
                 Resource('uci','wdbc-legacy','wdbc_names',BASE_URL+'wdbc.names','wdbc.names',TERMS,ATTRIBUTION,128*1024)]
    snapshots = []
    blobs = []
    for resource in resources:
        path = acquire(resource, root / 'snapshots', timeout=30, attempts=3)
        receipt = verify_snapshot(path,resource)
        if urlsplit(receipt['resolved_url']).hostname != 'archive.ics.uci.edu':
            raise ValueError('Unexpected final source host; snapshot not accepted')
        pinned = replace(resource,expected_sha256=receipt['sha256'])
        if acquire(pinned,root/'snapshots') != path:
            raise ValueError('Pinned snapshot identity mismatch')
        blobs.append((path/resource.filename).read_bytes())
        snapshots.append({'path':str(path),'receipt':receipt,'receipt_sha256':digest((path/'receipt.json').read_bytes())})
    analytical, quality = validate(*blobs)
    return analytical, quality, snapshots
