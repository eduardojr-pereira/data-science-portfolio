"""Responsibility: Retrospective unsupervised segmentation of the UCI Heart Disease cohorts.
Boundaries: Outcome and collection center never enter a distance or estimator; no acquisition.
"""
from collections import Counter, defaultdict
from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import linkage, cut_tree
from scipy.spatial.distance import squareform
from sklearn.cluster import KMeans, DBSCAN
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.decomposition import PCA
from threadpoolctl import threadpool_limits

SEED = 42
KS = tuple(range(2,7))
STARTS, REPEATS = 10, 30
FEATURES = ('age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal')
A = ('age','sex','cp','trestbps','restecg','thalach','exang','oldpeak')
B = ('age','sex','cp','restecg')
NUMERIC = {'age','trestbps','chol','thalach','oldpeak','ca','slope'}
CATEGORIES = {'sex':(0,1),'cp':(1,2,3,4),'fbs':(0,1),'restecg':(0,1,2),'exang':(0,1),'thal':(3,6,7)}
CENTERS = ('cleveland','hungary','switzerland','va_long_beach')
EPS_Q = (.50,.75,.90)
MIN_SAMPLES = (4,8,12)
PROTOCOL = dict(seed=SEED,k=list(KS),starts=STARTS,repeats=REPEATS,fraction=.8,minimum_cluster_fraction=.05,minimum_median_ari=.60,minimum_common_features=3,dbscan_quantiles=list(EPS_Q),dbscan_min_samples=list(MIN_SAMPLES),primary='A K-medoids; eligible by cluster size, positive silhouette and all 30 valid ARIs with median >= .60; rank silhouette, stability, smaller k',k1='objective reference only',outcome='post-selection descriptive only',center='sampling and post-selection diagnostics only',sampling='same full-profile groups and center-stratified draws for all methods within each scenario; A/B share draws',gower='equal original-variable weights; continuous and count ranges learned on fit; slope fixed ordinal ranks (1–3); nominal mismatch; pairwise available; constants excluded; held-out normalized distances clipped at one',kmeans='median/mode imputation, fit-only numeric standardization, complete one-hot blocks scaled by sqrt(2); slope ordinal',stability='ARI of refit vs full reference on shared observations; descriptive, dependent repeats; DBSCAN includes -1 in primary ARI and reports common non-noise ARI separately',dbscan='quantile of kth-neighbor distance including self; recomputed within each fit; lower bound machine epsilon; exploratory')

class OverlapError(ValueError): pass

def require(ok, msg):
    if not ok: raise ValueError(msg)

def digest(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def load_data(derived, pins):
    require({'features.csv', 'observations.csv'} <= pins.keys(), 'Missing required input pins')
    derived=Path(derived).resolve()
    for name,pin in pins.items():
        p=derived/name
        require(p.is_file() and not p.is_symlink() and p.stat().st_size==pin['size_bytes'] and digest(p)==pin['sha256'],f'Input drift: {name}')
    X=pd.read_csv(derived/'features.csv',dtype=float)
    M=pd.read_csv(derived/'observations.csv')
    require(tuple(X.columns)==FEATURES and X.shape==(920,13),'Feature schema mismatch')
    require(list(M.columns)==['row_position','center','source_member','source_line','num','disease_present'],'Metadata schema mismatch')
    require(M.row_position.tolist()==list(range(1,921)) and len(M)==920,'Row alignment mismatch')
    require(M.center.value_counts().to_dict()==dict(zip(CENTERS,[303,294,123,200])),'Center counts mismatch')
    require(M.num.isin(range(5)).all() and M.disease_present.isin([0,1]).all() and (M.disease_present==(M.num>0).astype(int)).all(),'Outcome coding mismatch')
    require(M.disease_present.value_counts().to_dict()=={0:411,1:509},'Outcome counts mismatch')
    require(not np.isinf(X.to_numpy()).any() and int(X.isna().sum().sum())==1932,'Missingness mismatch')
    for f,c in CATEGORIES.items(): require(X[f].dropna().isin(c).all(),f'Unexpected category: {f}')
    for f,c in {'slope':(1,2,3),'ca':(0,1,2,3)}.items(): require(X[f].dropna().isin(c).all(),f'Unexpected category: {f}')
    for f in ('age','trestbps','chol','thalach'): require((X[f].dropna()>0).all(),f'Invalid physiological value: {f}')
    coverage=X.notna().groupby(M.center).mean().reindex(CENTERS)
    require(tuple(coverage.columns[coverage.min()>=.7])==A and tuple(coverage.columns[coverage.min()>=.9])==B,'Coverage selection drift')
    return X,M,coverage

def gower(train, query=None, min_common=3):
    """Train-based geometry, symmetric square or rectangular query x train."""
    query=train if query is None else query
    require(tuple(query.columns)==tuple(train.columns),'Gower schema mismatch')
    n,m=len(query),len(train)
    accum=np.zeros((n,m),dtype=np.float64); common=np.zeros((n,m),dtype=np.uint8)
    excluded=[]; clips=0
    for f in train.columns:
        a=train[f].to_numpy(float); b=query[f].to_numpy(float)
        valid_a=np.isfinite(a); valid_b=np.isfinite(b)
        if np.unique(a[valid_a]).size<2: excluded.append(f); continue
        ok=valid_b[:,None]&valid_a[None,:]
        if f in NUMERIC:
            span=2. if f=='slope' else float(np.max(a[valid_a])-np.min(a[valid_a]))
            raw=np.abs(b[:,None]-a[None,:])/span
            clips+=int(np.count_nonzero(ok & (raw>1.)))
            d=np.minimum(raw,1.)
        else: d=(b[:,None]!=a[None,:]).astype(float)
        accum+=np.where(ok,d,0.); common+=ok
    if np.any(common<min_common):
        raise OverlapError(f'Pairs with fewer than {min_common} jointly observed nonconstant features: {int((common<min_common).sum())}; minimum={int(common.min())}')
    D=accum/common
    info=dict(min_common=int(common.min()),mean_common=float(common.mean()),excluded_constants=excluded,clipped_comparisons=clips,features=len(train.columns)-len(excluded))
    if query is train:
        require(np.allclose(D,D.T) and np.allclose(np.diag(D),0),'Non-symmetric Gower matrix')
        np.fill_diagonal(D,0.)
    require(np.isfinite(D).all() and D.min()>=0 and D.max()<=1+1e-12,'Invalid Gower distances')
    return D,info

def impute(train, query=None):
    query=train if query is None else query
    out=query.copy(); fills={}
    for f in train.columns:
        s=train[f].dropna(); require(len(s)>0,'All-missing fitting column: '+f)
        v=float(s.median() if f in NUMERIC-{'slope','ca'} else s.mode().iloc[0]); fills[f]=v
        out[f]=out[f].fillna(v)
    return out,fills

def euclidean(train, query=None):
    query=train if query is None else query
    t,fills=impute(train); q=query.fillna(fills); blocks=[]; unknown={}
    for f in t.columns:
        if f in NUMERIC:
            s=float(t[f].std(ddof=0));
            if s>0: blocks.append(((q[f].to_numpy()-float(t[f].mean()))/s)[:,None])
        else:
            cats=np.sort(t[f].unique()); unknown[f]=int((~q[f].isin(cats)).sum())
            if len(cats)>1: blocks.append((q[f].to_numpy()[:,None]==cats[None,:]).astype(float)/np.sqrt(2))
    require(bool(blocks),'No variable Euclidean features')
    Z=np.concatenate(blocks,axis=1); require(np.isfinite(Z).all(),'Invalid Euclidean representation')
    return Z,unknown

def assign(D, medoids, self_membership=True):
    labels=D[:,medoids].argmin(axis=1)
    if self_membership: labels[np.asarray(medoids)]=np.arange(len(medoids))
    return labels

def medoids_fit(D,k,seed=SEED,starts=STARTS,max_iter=100):
    """Multi-start alternate optimization, not exact PAM or a global optimum."""
    n=len(D); require(1<=k<=n,'Invalid k')
    if k==1:
        med=np.array([int(D.sum(axis=0).argmin())]); return np.zeros(n,int),med,float(D[:,med].sum()),True,1
    rng=np.random.default_rng(seed); best=None
    for start in range(starts):
        med=[int(rng.integers(n))]
        while len(med)<k:
            nearest=D[:,med].min(axis=1).copy(); nearest[med]=0
            available=np.setdiff1d(np.arange(n),med,assume_unique=False)
            med.append(int(rng.choice(n,p=nearest/nearest.sum())) if nearest.sum()>0 else int(rng.choice(available)))
        med=np.array(med,dtype=int); prior=np.inf; converged=False
        for it in range(max_iter):
            labels=assign(D,med); obj=float(D[np.arange(n),med[labels]].sum())
            require(obj<=prior+1e-8,'Medoid objective increased')
            next_med=[]
            for j,m in enumerate(med):
                members=np.flatnonzero(labels==j); costs=D[np.ix_(members,members)].sum(axis=0)
                # Retain old medoid on ties to prevent equivalent cycles.
                old=int(np.searchsorted(members,m)); i=int(costs.argmin())
                next_med.append(int(m if costs[old]<=costs[i]+1e-12 else members[i]))
            next_med=np.array(next_med)
            if np.array_equal(next_med,med): converged=True; break
            prior=obj; med=next_med
        labels=assign(D,med); obj=float(D[np.arange(n),med[labels]].sum()); require(obj<=prior+1e-8,'Final medoid objective increased')
        item=(labels,med,obj,converged,it+1)
        if best is None or (obj,not converged)<(best[2],not best[3]): best=item
    return best

def silhouette(data,labels,metric,noise=False):
    keep=labels!=-1 if noise else np.ones(len(labels),bool)
    l=labels[keep]; k=len(np.unique(l))
    if not 2<=k<len(l): return None
    d=data[np.ix_(keep,keep)] if metric=='precomputed' else data[keep]
    return float(silhouette_score(d,l,metric=metric))

def ari(a,b,remove_noise=False):
    keep=(a!=-1)&(b!=-1) if remove_noise else np.ones(len(a),bool)
    a,b=a[keep],b[keep]
    if len(a)<3 or min(len(np.unique(a)),len(np.unique(b)))<2 or max(len(np.unique(a)),len(np.unique(b)))==len(a): return None
    return float(adjusted_rand_score(a,b))

def profile_groups(X):
    keys=[tuple(None if np.isnan(v) else float(v) for v in row) for row in X.to_numpy(float)]
    lookup={}; ids=[]
    for key in keys:
        if key not in lookup: lookup[key]=len(lookup)
        ids.append(lookup[key])
    return np.array(ids)

def make_draws(centers,groups,repeats=REPEATS):
    rng=np.random.default_rng(SEED+900)
    centers=np.asarray(centers); groups=np.asarray(groups)
    require(all(len(set(centers[groups==g]))==1 for g in np.unique(groups)),'Duplicate group spans centers; sampling design needs review')
    draws=[]
    for _ in range(repeats):
        parts=[]
        for c in sorted(set(centers)):
            g=np.unique(groups[centers==c]); selected=rng.choice(g,size=max(1,round(.8*len(g))),replace=False)
            parts.extend(np.flatnonzero((centers==c)&np.isin(groups,selected)))
        ix=np.array(sorted(parts)); require(len(set(ix))==len(ix),'Duplicate draw positions')
        draws.append(ix)
    return draws

def dbscan_fit(D,m,q):
    radius=max(float(np.quantile(np.partition(D,m-1,axis=1)[:,m-1],q)),np.finfo(float).eps)
    model=DBSCAN(eps=radius,min_samples=m,metric='precomputed',n_jobs=1).fit(D)
    return model.labels_,radius,len(model.core_sample_indices_)

def config_key(method,k=None,m=None,q=None): return f'{method}:{k}' if k is not None else f'dbscan:{m}:{q:.2f}'

def fit_set(X, *, full, seed, ks=KS, starts=STARTS, dbscan=True):
    D,info=gower(X); Z,unknown=euclidean(X); tree=linkage(squareform(D,checks=True),method='average')
    configs={}; rows=[]
    def add(key,labels,method,metric,k=None,obj=None,converged=True,iterations=None,eps=None,m=None,q=None,core=None):
        labels=np.asarray(labels,int); configs[key]=labels
        if not full:
            rows.append(dict(config=key,converged=bool(converged),eps=eps,clusters=len(set(labels)-{-1})))
        if full:
            counts=Counter(labels); nonnoise=[n for lab,n in counts.items() if lab!=-1]; noise=counts.get(-1,0)
            score=silhouette(D if metric=='precomputed' else Z,labels,metric,noise=method=='dbscan')
            rows.append(dict(config=key,method=method,k=k,clusters=len(nonnoise),silhouette=score,geometry='gower' if metric=='precomputed' else 'euclidean',objective=obj,min_cluster_fraction=min(nonnoise)/len(labels) if nonnoise else 0.,noise_fraction=noise/len(labels),converged=bool(converged),iterations=iterations,eps=eps,min_samples=m,eps_quantile=q,core_points=core,border_points=len(labels)-noise-core if core is not None else None))
    with threadpool_limits(limits=1):
        if full:
            l,med,obj,conv,it=medoids_fit(D,1); rows.append(dict(config='kmedoids:1',method='kmedoids',k=1,clusters=1,geometry='gower',objective=obj,converged=True,iterations=it))
            one=KMeans(n_clusters=1,n_init=starts,random_state=seed).fit(Z);rows.append(dict(config='kmeans:1',method='kmeans',k=1,clusters=1,geometry='euclidean',objective=float(one.inertia_),converged=True,iterations=int(one.n_iter_)))
        for k in ks:
            l,med,obj,conv,it=medoids_fit(D,k,seed=seed+k,starts=starts)
            add(config_key('kmedoids',k),l,'kmedoids','precomputed',k,obj,conv,it)
            h=cut_tree(tree,n_clusters=[k]).ravel();add(config_key('hierarchical',k),h,'hierarchical','precomputed',k)
            km=KMeans(n_clusters=k,n_init=starts,random_state=seed+k,max_iter=300).fit(Z)
            add(config_key('kmeans',k),km.labels_,'kmeans','euclidean',k,float(km.inertia_),km.n_iter_<300,int(km.n_iter_))
        if dbscan:
            for m in MIN_SAMPLES:
                for q in EPS_Q:
                    l,r,c=dbscan_fit(D,m,q);add(config_key('dbscan',m=m,q=q),l,'dbscan','precomputed',eps=r,m=m,q=q,core=c)
    return configs,rows,info,tree,Z,D

def scenario_fit(X,centers,groups,name,positions,*,repeats=REPEATS,ks=KS,starts=STARTS,dbscan=True):
    print(f'Scenario {name}: {len(X)} rows, {len(X.columns)} attributes',flush=True)
    labels,rows,geometry,tree,Z,D=fit_set(X,full=True,seed=SEED,ks=ks,starts=starts,dbscan=dbscan)
    draws=make_draws(centers,groups,repeats); stability=[]; membership=[]; refits={}
    for rep,ix in enumerate(draws):
        membership.append({'scenario':name,'repeat':rep+1,'row_positions':np.asarray(positions)[ix].tolist()})
        sub,subrows,info,_,_,_=fit_set(X.iloc[ix],full=False,seed=SEED+1000+rep,ks=ks,starts=starts,dbscan=dbscan)
        details={row['config']:row for row in subrows}
        require(list(sub)==list(labels),'Refit configuration order mismatch')
        refits[f'repeat_{rep+1:02d}']=np.stack([sub[k] for k in labels]).astype(np.int16)
        for key,l in sub.items():
            ref=labels[key][ix]; is_db=key.startswith('dbscan:')
            stability.append(dict(scenario=name,config=key,repeat=rep+1,rows=len(ix),ari=ari(ref,l) if details[key]['converged'] else None,converged=details[key]['converged'],eps=details[key]['eps'],clusters=details[key]['clusters'],min_common=info['min_common'],ari_common_nonnoise=ari(ref,l,True) if is_db else None,common_nonnoise_fraction=float(((ref!=-1)&(l!=-1)).mean()) if is_db else None))
        if (rep+1)%5==0 or rep+1==repeats: print(f'{name}: {rep+1}/{repeats} resamples',flush=True)
    st=pd.DataFrame(stability); metrics=pd.DataFrame(rows); metrics.insert(0,'scenario',name)
    for i,row in metrics.iterrows():
        vals=st.loc[st.config==row.config,'ari'].dropna()
        metrics.loc[i,'valid_repeats']=int(len(vals))
        if len(vals):
            for key,value in [('median_ari',vals.median()),('ari_q25',vals.quantile(.25)),('ari_q75',vals.quantile(.75)),('ari_min',vals.min()),('ari_max',vals.max())]: metrics.loc[i,key]=value
    return dict(name=name,positions=np.asarray(positions),labels=labels,metrics=metrics,stability=st,membership=membership,refits=refits,geometry=geometry,tree=tree,Z=Z,D=D)

def select_primary(metrics,repeats=REPEATS):
    a=metrics[(metrics.scenario=='A')&(metrics.method=='kmedoids')&(metrics.k>=2)].copy()
    valid=a[(a.clusters==a.k)&(a.min_cluster_fraction>=.05)&(a.silhouette>0)&(a.median_ari>=.6)&(a.valid_repeats==repeats)&(a.converged==True)]
    ordered=lambda t:t.sort_values(['silhouette','median_ari','k'],ascending=[False,False,True],na_position='last')
    accepted=not valid.empty
    pool=valid if accepted else a[a.silhouette.notna()]
    if pool.empty: return dict(accepted=False,k=None,reason='No defined candidate silhouette')
    row=ordered(pool).iloc[0]
    return dict(accepted=accepted,k=int(row.k),silhouette=float(row.silhouette),median_ari=float(row.median_ari) if pd.notna(row.median_ari) else None,reason='Meets prespecified exploratory thresholds' if accepted else 'No eligible robust candidate; diagnostic reference only')

def compare(ref_ids,ref_labels,ids,labels):
    common,a,b=np.intersect1d(ref_ids,ids,return_indices=True)
    return len(common),ari(ref_labels[a],labels[b])

def sensitivity(X,M,groups,results,selection,starts=STARTS):
    k=selection['k']; rows=[]
    if k is None: return pd.DataFrame([dict(test='not_applicable',status='NO_REFERENCE')])
    base=results['A']; ref=base['labels'][config_key('kmedoids',k)]; ids=base['positions']
    def add(test,subids,l,**extra):
        n,s=compare(ids,ref,subids,l);rows.append(dict(test=test,status='OK' if s is not None else 'DEGENERATE',rows=n,ari=s,**extra))
    for name in ('B','C'):
        r=results[name];add('scenario_'+name,r['positions'],r['labels'][config_key('kmedoids',k)])
    x=X.loc[:,A]; complete=x.notna().all(axis=1).to_numpy(); unique=~pd.Series(groups).duplicated().to_numpy()
    for name,frame,idx in [('complete_cases',x.loc[complete],ids[complete]),('pooled_imputation',impute(x)[0],ids),('exclude_sex',x.drop(columns='sex'),ids),('collapse_full_profile_duplicates',x.loc[unique],ids[unique])]:
        try:
            d,_=gower(frame);l,_,_,conv,_=medoids_fit(d,k,seed=SEED+k,starts=starts);add(name,idx,l,converged=conv)
        except OverlapError as e: rows.append(dict(test=name,status='BLOCKED_OVERLAP',detail=str(e),rows=len(idx)))
    for c in CENTERS:
        train=M.center.to_numpy()!=c; test=~train
        try:
            t=x.loc[train]; q=x.loc[test]; d,_=gower(t); l,med,_,conv,_=medoids_fit(d,k,seed=SEED+k,starts=starts); add('leave_'+c+'_train',ids[train],l,converged=conv)
            # Only the held-out-to-medoid distances are needed for assignment.
            dq,info=gower(t,q); held=assign(dq,med,self_membership=False)
            add('leave_'+c+'_heldout',ids[test],held,mean_distance=float(dq[:,med].min(axis=1).mean()),min_common=info['min_common'],converged=conv)
        except OverlapError as e: rows.append(dict(test='leave_'+c+'_heldout',status='BLOCKED_OVERLAP',detail=str(e),rows=int(test.sum())))
    return pd.DataFrame(rows)

def cramers_v(a,b):
    t=pd.crosstab(a,b).to_numpy(float); n=t.sum()
    if min(t.shape)<2 or not n: return None
    e=t.sum(axis=1)[:,None]*t.sum(axis=0)[None,:]/n
    return float(np.sqrt(((t-e)**2/e).sum()/(n*(min(t.shape)-1))))

def characterize(X,M,results,selection):
    if selection['k'] is None: return {name:pd.DataFrame(columns=cols) for name,cols in [('profiles',['cluster','feature','n','observed','median','q25','q75','category','count','fraction_observed']),('centers',['cluster','center','records']),('outcomes',['cluster','center','records','disease_present','observed_fraction']),('missingness',['cluster','center','feature','missing','records']),('associations',['variable','cramers_v'])]}
    l=results['A']['labels'][config_key('kmedoids',selection['k'])]; z=X.loc[:,A]; rows=[]
    for c in sorted(set(l)):
        for f in A:
            s=z.loc[l==c,f]; obs=s.dropna(); common=dict(cluster=int(c)+1,feature=f,n=len(s),observed=len(obs))
            if f in NUMERIC: rows.append(dict(**common,median=float(obs.median()) if len(obs) else None,q25=float(obs.quantile(.25)) if len(obs) else None,q75=float(obs.quantile(.75)) if len(obs) else None))
            else:
                for cat in CATEGORIES[f]: rows.append(dict(**common,category=cat,count=int((obs==cat).sum()),fraction_observed=float((obs==cat).mean()) if len(obs) else None))
    meta=M[['center','disease_present']].assign(cluster=l+1); center=meta.groupby(['cluster','center']).size().rename('records').reset_index()
    outcomes=meta.groupby(['cluster','center']).disease_present.agg(records='size',disease_present='sum',observed_fraction='mean').reset_index()
    missing=[]
    for (cl,ce),ix in meta.groupby(['cluster','center']).groups.items():
        for f in A: missing.append(dict(cluster=cl,center=ce,feature=f,missing=int(z.loc[ix,f].isna().sum()),records=len(ix)))
    assoc=[dict(variable='center',cramers_v=cramers_v(l,M.center)),dict(variable='disease_present',cramers_v=cramers_v(l,M.disease_present))]
    for f in A: assoc.append(dict(variable='missing_'+f,cramers_v=cramers_v(l,z[f].isna())))
    return dict(profiles=pd.DataFrame(rows),centers=center,outcomes=outcomes,missingness=pd.DataFrame(missing),associations=pd.DataFrame(assoc))

def projection_summary(result,selection,bins=18):
    """Aggregate PCA grid only; do not publish patient-level coordinates."""
    z=result['Z']; pca=PCA(n_components=2,svd_solver='full'); coords=pca.fit_transform(z)
    k=selection['k']; labels=result['labels'][config_key('kmedoids',k)] if k else np.zeros(len(z),int)
    # Common bins across labels, suppress cells below 5 records in proposed visual.
    xe=np.linspace(coords[:,0].min(),coords[:,0].max()+1e-9,bins+1);ye=np.linspace(coords[:,1].min(),coords[:,1].max()+1e-9,bins+1)
    rows=[]; suppressed=0
    for c in sorted(set(labels)):
        h,_,_=np.histogram2d(coords[labels==c,0],coords[labels==c,1],bins=[xe,ye]); suppressed+=int(h[h<5].sum())
        for i,j in zip(*np.where(h>=5)): rows.append(dict(cluster=int(c)+1,pc1=float((xe[i]+xe[i+1])/2),pc2=float((ye[j]+ye[j+1])/2),records=int(h[i,j])))
    return pd.DataFrame(rows,columns=['cluster','pc1','pc2','records']),dict(explained_variance=pca.explained_variance_ratio_.tolist(),suppressed_records=suppressed,bins=bins,threshold=5)
