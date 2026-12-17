"""Responsibility: Compute weighted wage analyses and statistical summaries.
Boundaries: No acquisition or row-level export.
"""
import hashlib
import numpy as np
Z=1.95996398454
OFFICIAL={'working_age': (175729000.0, 500.0), 'employed': (103638000.0, 500.0), 'unemployed': (5628000.0, 500.0), 'employment_rate_pct': (59.0, 0.05), 'unemployment_rate_pct': (5.2, 0.05), 'monthly_real_mean': (3790.0, 0.5), 'private_signed': (39413000.0, 500.0), 'private_unsigned': (13737000.0, 500.0)}
def require(ok,msg):
    if not ok: raise RuntimeError(msg)

def numeric(a):
    t=np.char.strip(a); out=np.full(len(t),np.nan); present=t!=b''; out[present]=t[present].astype(float); return out

def metric(y,p,w):
    y,p,w=map(np.asarray,(y,p,w))
    require(y.ndim==p.ndim==w.ndim==1 and y.shape==p.shape==w.shape and y.size>0, 'Invalid metric shape')
    require(np.isfinite(y).all() and np.isfinite(p).all(), 'Nonfinite metric values')
    require(np.isfinite(w).all() and (w>=0).all() and np.isfinite(w.sum()) and w.sum()>0, 'Invalid metric weights')
    e=y-p; mu=np.average(y,weights=w)
    denominator=np.sum(w*(y-mu)**2)
    require(np.isfinite(denominator) and denominator>0, 'Invalid R2 denominator')
    return {'weighted_mae_log':float(np.average(abs(e),weights=w)), 'weighted_rmse_log':float(np.sqrt(np.average(e**2,weights=w))), 'weighted_r2_log':float(1-np.sum(w*e**2)/denominator)}

def split_group(upa):
    unique,inv=np.unique(upa,return_inverse=True)
    held=np.array([int.from_bytes(hashlib.sha256(b'LLB_WAGE_G01_SPLIT_V1:'+bytes(x)).digest()[:8],'big')%5==0 for x in unique])
    return held[inv]

def design(age,school,sex,uf,urban,occupation,extended):
    exp=np.maximum(age-school-6,0)/10
    cols=[np.ones(len(age)),school,exp,exp**2]; names=['intercept','school_years_capped16','potential_experience_decades','potential_experience_decades_squared']
    if extended:
        cols.extend([(sex==2).astype(float),(urban==1).astype(float)])
        names.extend(['female','urban'])
        region=uf//10
        for code in (1,2,4,5):
            cols.append((region==code).astype(float)); names.append('region_'+str(code)+'_vs_3')
        for code in range(2,11):
            cols.append((occupation==code).astype(float)); names.append('employment_position_'+str(code)+'_vs_1')
    return np.column_stack(cols),names
def fit(x,y,w):
    require(np.isfinite(w).all() and (w>=0).all() and w.sum()>0,'Invalid weights')
    # Direct weighted least squares, independent of pilot normal equations.
    s=np.sqrt(w/w.mean()); b,_,rank,sv=np.linalg.lstsq(x*s[:,None],y*s,rcond=None)
    require(rank==x.shape[1] and np.isfinite(b).all() and sv[-1]>0,'Rank failure')
    return b,float(sv[0]/sv[-1])

def inference(point,rep):
    p=np.asarray(point,float); r=np.asarray(rep,float)
    require(r.shape==(200,len(p)) and np.isfinite(r).all(),'Incomplete replicates')
    delta=r-p; c=np.einsum('ri,rj->ij',delta,delta)/199
    se=np.sqrt(c.diagonal()); require(np.linalg.eigvalsh(c).min()>=-1e-10,'Covariance not PSD')
    return {'point':p.tolist(),'se':se.tolist(),'normal_ci95_lower':(p-Z*se).tolist(),'normal_ci95_upper':(p+Z*se).tolist(),'covariance':c.tolist(),'replicates_valid':200,'scale':1/199,'center':'full_sample_estimate'}

def quantiles_sorted(y,w,probs=(.1,.25,.5,.75,.9)):
    require(len(y)>0 and np.isfinite(y).all() and np.isfinite(w).all() and (w>=0).all() and w.sum()>0,'Invalid quantile input')
    require(np.all(y[1:]>=y[:-1]),'Unsorted quantile input')
    c=np.cumsum(w); return y[np.minimum(np.searchsorted(c,np.asarray(probs)*c[-1],side='left'),len(y)-1)]

def decomposition(xm,ym,wm,xf,yf,wf):
    bm,cm=fit(xm,ym,wm); bf,cf=fit(xf,yf,wf)
    m=np.average(xm,axis=0,weights=wm); f=np.average(xf,axis=0,weights=wf)
    gap=np.average(ym,weights=wm)-np.average(yf,weights=wf)
    # Two reference structures, both exact identities; no discrimination label.
    e_m=(m-f)@bm; u_m=f@(bm-bf)
    e_f=(m-f)@bf; u_f=m@(bm-bf)
    require(abs(gap-e_m-u_m)<1e-8 and abs(gap-e_f-u_f)<1e-8,'Decomposition identity failure')
    return np.array([gap,e_m,u_m,e_f,u_f]),max(cm,cf)

def audit_inference(a):
    p=np.array(a['point']); c=np.array(a['covariance']); se=np.array(a['se']);
    require(c.shape==(len(p),len(p)) and np.isfinite(c).all() and np.isfinite(p).all(),'Invalid covariance')
    np.testing.assert_allclose(c,c.T,rtol=0,atol=1e-12)
    require(np.linalg.eigvalsh(c).min()>=-1e-10,'Covariance not PSD')
    np.testing.assert_allclose(se,np.sqrt(c.diagonal()),rtol=1e-12,atol=1e-12)
    np.testing.assert_allclose(a['normal_ci95_lower'],p-Z*se,atol=1e-10,rtol=0)
    np.testing.assert_allclose(a['normal_ci95_upper'],p+Z*se,atol=1e-10,rtol=0)
    require(a['replicates_valid']==200 and abs(a['scale']-1/199)<1e-15 and a['center']=='full_sample_estimate','Replicate convention mismatch')
def benchmark(v,f):
    w=v['V1028']; age=v['V2009']>=14; occupied=age&(v['VD4002']==1); unemployed=age&(v['VD4002']==2); labor=age&(v['VD4001']==1)
    require(np.array_equal(labor,occupied|unemployed),'Labor force classification mismatch')
    require(np.all(np.isfinite(w)&(w>0)),'Invalid main weights')
    income=v['VD4019']; earning=occupied&np.isfinite(income)&(income>0)
    require(earning.any() and w[labor].sum()>0,'Invalid benchmark domain')
    return {'working_age':float(w[age].sum()),'employed':float(w[occupied].sum()),'unemployed':float(w[unemployed].sum()),'employment_rate_pct':float(100*w[occupied].sum()/w[age].sum()),'unemployment_rate_pct':float(100*w[unemployed].sum()/w[labor].sum()),'monthly_real_mean':float(np.average(income[earning]*f[earning],weights=w[earning])),'private_signed':float(w[occupied&(v['VD4009']==1)].sum()),'private_unsigned':float(w[occupied&(v['VD4009']==2)].sum())}

def compare(values,reference=OFFICIAL):
    return {k:{'local':float(values[k]),'published':float(ref),'difference':float(values[k]-ref),'rounding_tolerance':float(tol),'status':'PASS' if abs(values[k]-ref)<=tol+1e-9 else 'REVIEW'} for k,(ref,tol) in reference.items()}

def analyze(a, rw, factors):
    """Recompute all estimands from authenticated arrays; return aggregate evidence only.
    Run explicitly with BLAS threads limited to one. No private values are returned.
    The held-out groups are fixed and previously examined; no model selection here.
    """
    require(rw.shape==(len(a),200),'Invalid replicate shape')
    v={k:numeric(a[k]) for k in ['V1028','V2009','V2007','UF','V1022','VD3005','VD4001','VD4002','VD4009','VD4019','VD4031']}
    age,sex,uf,urban,school,occ,w=[v[k] for k in ('V2009','V2007','UF','V1022','VD3005','VD4009','V1028')]
    f=np.array([factors[str(int(x))] for x in uf]); require(np.all(np.isfinite(f)&(f>0)),'Invalid deflator')
    official=compare(benchmark(v,f))
    adult=age>=14; employed=adult&(v['VD4002']==1); positive=employed&(v['VD4019']>0)&(v['VD4031']>=1)&(v['VD4031']<=120)
    mask=positive&np.isin(school,np.arange(17))&np.isin(sex,[1,2])&np.isin(urban,[1,2])&np.isin(occ,np.arange(1,11)); ix=np.flatnonzero(mask)
    wage=v['VD4019'][ix]*f[ix]/(v['VD4031'][ix]*52/12); y=np.log(wage); ww=w[ix]; age,school,sex,uf,urban,occ=[t[ix] for t in (age,school,sex,uf,urban,occ)]
    upa=a['UPA'][ix]; hold=split_group(upa); require(hold.any() and (~hold).any() and not np.intersect1d(upa[hold],upa[~hold]).size,'Group overlap')
    x,n=design(age,school,sex,uf,urban,occ,False); xe,ne=design(age,school,sex,uf,urban,occ,True); keep=occ!=10
    male=sex==1; female=sex==2; region=uf//10; groups=[male,female]+[region==k for k in range(1,6)]; means_groups=[np.ones(len(ix),bool)]+groups+[np.isin(occ,[1,3,5,7]),np.isin(occ,[2,4,6])]
    core=xe[:,[0,1,2,3,5,6,7,8,9]]; xm,xf=core[male],core[female]; ym,yf=y[male],y[female]
    gx=[x[m] for m in groups]; gy=[y[m] for m in groups]; orders=[np.flatnonzero(m)[np.argsort(wage[m],kind='stable')] for m in [np.ones(len(y),bool),male,female]]; sy=[wage[o] for o in orders]
    def estimates(wt):
        dec,_=decomposition(xm,ym,wt[male],xf,yf,wt[female]); slopes=np.array([fit(xx,yy,wt[m])[0][1] for xx,yy,m in zip(gx,gy,groups)])
        qs=np.concatenate([quantiles_sorted(z,wt[o]) for z,o in zip(sy,orders)])
        means=np.array([np.average(wage[m],weights=wt[m]) for m in means_groups]); contrasts=np.array([means[2]-means[1],100*(means[2]/means[1]-1),slopes[1]-slopes[0]])
        return [fit(x,y,wt)[0],fit(xe,y,wt)[0],means,dec,slopes,qs,contrasts,fit(xe[keep,:-1],y[keep],wt[keep])[0]]
    p=estimates(ww); reps=[[] for _ in p]; min_n={str(k):len(ix) for k in range(1,11)}
    for j in range(200):
        col=np.asarray(rw[:,j]);require(np.all(np.isfinite(col)&(col>=0)),'Invalid replicate weights'); wt=col[ix]
        for k,b in enumerate(estimates(wt)): reps[k].append(b)
        for k in range(1,11):min_n[str(k)]=min(min_n[str(k)],int(np.count_nonzero(wt[occ==k]>0)))
    names=['mincer','extended','hourly_mean','oaxaca_blinder','schooling_heterogeneity','quantiles','contrasts','rare_position_sensitivity']; results={k:inference(b,r) for k,b,r in zip(names,p,reps)}
    for v0 in results.values():audit_inference(v0)
    results['benchmark']=official;results['domain']={'all':len(a),'age_14_plus':int(adult.sum()),'occupied':int(employed.sum()),'positive_income_hours':int(positive.sum()),'complete':len(ix)}
    results['metrics']={'constant':metric(y[hold],np.full(hold.sum(),np.average(y[~hold],weights=ww[~hold])),ww[hold])}
    for k,xx in [('mincer',x),('extended',xe)]:results['metrics'][k]=metric(y[hold],xx[hold]@fit(xx[~hold],y[~hold],ww[~hold])[0],ww[hold])
    results['support']={str(k):{'n':int((occ==k).sum()),'upas':int(len(np.unique(upa[occ==k]))),'min_positive_rep_n':min_n[str(k)]} for k in range(1,11)}
    return results
