"""Responsibility: Reproduce the prespecified cross-sectional scientific analysis.
Boundaries: Explicit invocation only; no acquisition, Git writes or publication.
"""
import warnings
import json
import numpy as np
import pandas as pd
from scipy.special import logit
from scipy.stats import t
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss, log_loss, roc_curve
from sklearn.exceptions import ConvergenceWarning
import survey_design

SEED=2026

B1=['age','sex','education','income_ratio','smoking']

B2=B1+['bmi','waist','systolic','diastolic']

CATEGORICAL=['sex','education','smoking']

GRID={'dummy':[{}], 'logistic':[{'C':.1},{'C':1.}],
      'random_forest':[{'max_depth':5,'min_samples_leaf':15},{'max_depth':9,'min_samples_leaf':10}],
      'hist_gradient_boosting':[{'max_leaf_nodes':7,'l2_regularization':2.},{'max_leaf_nodes':15,'l2_regularization':5.}]}

def require(condition,message):
    if not condition: raise RuntimeError(message)

def prepare(frame):
    """Deterministic recodes only; no learned transformations before partitioning."""
    f=frame.copy()
    require(set(f.DIQ010.dropna().unique())<={1,2,3,7,9},'Unexpected diagnosis code')
    require(set(f.SMQ020.dropna().unique())<={1,2,7,9},'Unexpected SMQ020 code')
    require(set(f.SMQ040.dropna().unique())<={1,2,3,7,9},'Unexpected SMQ040 code')
    require(set(f.DMDEDUC2.dropna().unique())<={1,2,3,4,5,7,9},'Unexpected education code')
    f['age']=f.RIDAGEYR.astype(float)
    f['sex']=f.RIAGENDR.where(f.RIAGENDR.isin([1,2])).astype(float)
    f['education']=f.DMDEDUC2.where(f.DMDEDUC2.isin([1,2,3,4,5])).astype(float)
    f['income_ratio']=f.INDFMPIR.where(f.INDFMPIR.between(0,5)).astype(float)
    f['smoking']=np.nan
    f.loc[f.SMQ020.eq(2),'smoking']=0. # never reached 100 cigarettes; structural skip, not missing
    f.loc[f.SMQ020.eq(1)&f.SMQ040.eq(3),'smoking']=1. # former
    f.loc[f.SMQ020.eq(1)&f.SMQ040.isin([1,2]),'smoking']=2. # current
    f['bmi']=f.BMXBMI.where(f.BMXBMI.gt(0)).astype(float)
    f['waist']=f.BMXWAIST.where(f.BMXWAIST.gt(0)).astype(float)
    # Mean of available paired readings; do not use a partial systolic-only measurement.
    sys_cols=[];dia_cols=[]
    for i in (1,2,3):
        a,b=f[f'BPXOSY{i}'],f[f'BPXODI{i}']; valid=a.gt(b)&a.le(300)&b.gt(0)
        sys_cols.append(a.where(valid));dia_cols.append(b.where(valid))
    f['systolic']=pd.concat(sys_cols,axis=1).mean(axis=1)
    f['diastolic']=pd.concat(dia_cols,axis=1).mean(axis=1)
    f['adult']=f.RIDAGEYR.ge(20); f['known_report']=f.DIQ010.isin([1,2,3]);f['diagnosed']=f.DIQ010.eq(1)
    f['not_known_pregnant']=~f.RIDEXPRG.eq(1)
    f['both_labs']=f.LBXGH.notna()&f.LBXGLU.notna()
    f['a1c_high']=f.LBXGH.ge(6.5);f['glucose_high']=f.LBXGLU.ge(126)
    f['glycemic_flag']=f.a1c_high|f.glucose_high
    f['psu_group']=f.SDMVSTRA.astype(int).astype(str)+':'+f.SDMVPSU.astype(int).astype(str)
    return f

def make_pipeline(features,model,params,seed):
    require(features in (B1,B2),'Feature allowlist violation')
    nums=[c for c in features if c not in CATEGORICAL];cats=[c for c in features if c in CATEGORICAL]
    pre=ColumnTransformer([
        ('num',Pipeline([('impute',SimpleImputer(strategy='median',add_indicator=True,keep_empty_features=True)),('scale',StandardScaler())]),nums),
        ('cat',Pipeline([('impute',SimpleImputer(strategy='constant',fill_value=-1,keep_empty_features=True)),('encode',OneHotEncoder(handle_unknown='ignore',sparse_output=False))]),cats)],sparse_threshold=0.)
    estimators={'dummy':lambda:DummyClassifier(strategy='prior'),
        'logistic':lambda:LogisticRegression(**params,max_iter=1000,random_state=seed),
        'random_forest':lambda:RandomForestClassifier(**params,n_estimators=100,random_state=seed,n_jobs=1),
        'hist_gradient_boosting':lambda:HistGradientBoostingClassifier(**params,max_iter=100,learning_rate=.08,early_stopping=False,random_state=seed)}
    return Pipeline([('preprocess',pre),('model',estimators[model]())])

def group_folds(groups,strata,k,seed):
    """Outcome-blind deterministic grouping; balance sizes and separate same-stratum PSUs.
    Works for subsets with one PSU per stratum; it is predictive CV, not design variance estimation.
    """
    groups=np.asarray(groups);strata=np.asarray(strata)
    unique=np.unique(groups);require(len(unique)>=k,'Too few PSU groups for folds')
    rng=np.random.default_rng(seed); ids=rng.permutation(unique)
    counts={g:int((groups==g).sum()) for g in unique}
    h={g:str(np.unique(strata[groups==g])[0]) for g in unique}
    require(all(len(np.unique(strata[groups==g]))==1 for g in unique),'Group crosses stratum')
    # Stable sort after seeded shuffle; assign large groups first.
    ids=sorted(ids,key=lambda g:-counts[g]); sizes=np.zeros(k,int);assigned={};used={}
    for g in ids:
        options=[i for i in range(k) if i not in used.get(h[g],set())]
        require(bool(options),'Cannot separate same-stratum groups')
        chosen=min(options,key=lambda i:(sizes[i],i));assigned[g]=chosen
        used.setdefault(h[g],set()).add(chosen);sizes[chosen]+=counts[g]
    fold=np.array([assigned[g] for g in groups],int)
    require(set(fold)==set(range(k)),'Empty fold')
    require(all(len(np.unique(fold[groups==g]))==1 for g in unique),'Group leakage')
    return fold

def verify_folds(fold,y,groups):
    for i in np.unique(fold):
        tr=fold!=i;te=~tr
        require(set(groups[tr]).isdisjoint(groups[te]),'PSU leakage')
        require(len(np.unique(y[tr]))==len(np.unique(y[te]))==2,'Fold lacks outcome class; no outcome-driven resplit')

def fit_prob(x,y,w,tr,te,features,model,params,seed):
    require(not np.intersect1d(tr,te).size,'Row overlap')
    pipe=make_pipeline(features,model,params,seed)
    with warnings.catch_warnings():
        warnings.simplefilter('error',ConvergenceWarning)
        pipe.fit(x.iloc[tr],y[tr],model__sample_weight=w[tr]/w[tr].mean())
    p=pipe.predict_proba(x.iloc[te])[:,1]
    require(np.isfinite(p).all() and ((p>=0)&(p<=1)).all(),'Invalid probabilities')
    return p,pipe

def calibrator(p,y,w):
    # Sigmoid recalibration on cross-fitted training scores only; constant-score baseline stays prior.
    if np.ptp(p)<1e-10: return None
    z=logit(np.clip(p,1e-6,1-1e-6)).reshape(-1,1)
    m=LogisticRegression(C=100,max_iter=1000,random_state=SEED)
    m.fit(z,y,sample_weight=w/w.mean());return m

def calibrated(m,p):
    return p.copy() if m is None else m.predict_proba(logit(np.clip(p,1e-6,1-1e-6)).reshape(-1,1))[:,1]

def select_threshold(y,p,w):
    fpr,tpr,thresholds=roc_curve(y,p,sample_weight=w,drop_intermediate=False)
    options=np.flatnonzero((tpr>=.8-1e-12)&np.isfinite(thresholds)&(thresholds>=0)&(thresholds<=1))
    require(len(options)>0,'No sensitivity target threshold')
    idx=min(options,key=lambda i:(fpr[i],-tpr[i],-thresholds[i]));return float(thresholds[idx])

def metrics(y,p,pred,w):
    y=np.asarray(y);p=np.asarray(p);pred=np.asarray(pred);w=np.asarray(w,float)
    require(y.ndim==p.ndim==pred.ndim==w.ndim==1 and y.shape==p.shape==pred.shape==w.shape and y.size>0, 'Invalid metric shape')
    require(np.isin(y,[0,1]).all() and len(np.unique(y))==2 and np.isin(pred,[0,1]).all(), 'Invalid binary metric domain')
    require(np.isfinite(p).all() and ((p>=0)&(p<=1)).all(), 'Invalid probability domain')
    require(np.isfinite(w).all() and (w>0).all() and np.isfinite(w.sum()), 'Invalid metric weights')
    tp=float(w[(y==1)&(pred==1)].sum());fn=float(w[(y==1)&(pred==0)].sum());tn=float(w[(y==0)&(pred==0)].sum());fp=float(w[(y==0)&(pred==1)].sum())
    div=lambda a,b:float(a/b) if b else None
    sens=div(tp,tp+fn);spec=div(tn,tn+fp)
    return {'n':len(y),'positive_n':int(y.sum()),'prevalence':float(w@y/w.sum()),'roc_auc':float(roc_auc_score(y,p,sample_weight=w)),
        'average_precision':float(average_precision_score(y,p,sample_weight=w)),'brier':float(brier_score_loss(y,p,sample_weight=w)),
        'log_loss':float(log_loss(y,p,sample_weight=w,labels=[0,1])),'sensitivity':sens,'specificity':spec,'precision':div(tp,tp+fp),
        'negative_predictive_value':div(tn,tn+fn),'f1':div(2*tp,2*tp+fp+fn),'balanced_accuracy':(sens+spec)/2,
        'weighted_confusion_proportions':{'tp':tp/w.sum(),'fn':fn/w.sum(),'tn':tn/w.sum(),'fp':fp/w.sum()}}

def calibration_bins(y,p,w):
    # Fixed equal-width bins; suppress sparse bins (not a formal design-based reliability rule).
    bins=np.minimum((p*10).astype(int),9);out=[]
    for i in range(10):
        a=bins==i
        if int(a.sum())>=30:
            out.append({'bin':i,'n':int(a.sum()),'predicted':float(np.average(p[a],weights=w[a])),'observed':float(np.average(y[a],weights=w[a]))})
    return out

def curves(y,p,w):
    # Aggregate fixed threshold grid, not individual observed thresholds.
    rows=[]
    for th in np.linspace(0,1,101):
        a=p>=th;tp=w[a&(y==1)].sum();fp=w[a&(y==0)].sum();pos=w[y==1].sum();neg=w[y==0].sum()
        rows.append({'threshold':float(th),'tpr':float(tp/pos),'fpr':float(fp/neg),'precision':float(tp/(tp+fp)) if tp+fp else None})
    return rows

def subgroup_metrics(f,y,p,pred,w):
    out={}
    cats={'sex':f.RIAGENDR,'age_group':pd.cut(f.age,[19,39,59,np.inf],labels=['20-39','40-59','60+']),'race_ethnicity':f.RIDRETH3}
    for name,values in cats.items():
        rows={}
        for v in values.dropna().unique():
            d=values.eq(v).to_numpy();n=int(d.sum());pos=int(y[d].sum())
            rows[str(v)]={'n':n,'status':'SUPPRESSED_SMALL_CLASS_COUNT'} if n<30 or min(pos,n-pos)<10 else {'status':'EXPLORATORY_NOT_DESIGN_BASED_CI',**metrics(y[d],p[d],pred[d],w[d])}
        out[name]=rows
    return out

def model_suite(f,features,outcome,weight,outer,grid=GRID,permutation_repeats=3):
    """Nested grouped CV. Inner OOF scores select parameters, fit calibration and set threshold.
    Outer folds never tune. All candidate families reported; no winner selected on outer scores.
    """
    x=f[features].reset_index(drop=True);y=f[outcome].to_numpy(dtype=int);w=f[weight].to_numpy(float)
    groups=f.psu_group.to_numpy();strata=f.SDMVSTRA.to_numpy();verify_folds(outer,y,groups)
    result={};require(set(x.columns)==set(features),'Predictor scope mismatch')
    for name,choices in grid.items():
        raw=np.full(len(y),np.nan);prob=raw.copy();pred=np.full(len(y),-1);fold_results=[];importance={c:[] for c in features}
        for fold in sorted(np.unique(outer)):
            tr=np.flatnonzero(outer!=fold);te=np.flatnonzero(outer==fold)
            inner=group_folds(groups[tr],strata[tr],3,SEED+int(fold)+10);verify_folds(inner,y[tr],groups[tr])
            candidates=[]
            for params in choices:
                oo=np.full(len(tr),np.nan)
                for i in sorted(np.unique(inner)):
                    it=tr[inner!=i];iv=tr[inner==i]
                    pp,_=fit_prob(x,y,w,it,iv,features,name,params,SEED+int(fold));oo[inner==i]=pp
                require(np.isfinite(oo).all(),'Missing inner prediction')
                candidates.append((float(average_precision_score(y[tr],oo,sample_weight=w[tr])),params,oo))
            score,params,oo=max(candidates,key=lambda a:a[0])
            # Cross-fit recalibration for threshold selection; final calibration uses all inner OOF scores.
            inner_cal=np.full(len(tr),np.nan)
            if name=='dummy':
                inner_cal=oo.copy();cal=None  # Preserve weighted training-prior baseline.
            else:
                for i in sorted(np.unique(inner)):
                    a=inner!=i;b=~a;m=calibrator(oo[a],y[tr][a],w[tr][a]);inner_cal[b]=calibrated(m,oo[b])
                cal=calibrator(oo,y[tr],w[tr])
            require(np.isfinite(inner_cal).all(),'Incomplete inner calibration')
            threshold=select_threshold(y[tr],inner_cal,w[tr])
            pp,pipe=fit_prob(x,y,w,tr,te,features,name,params,SEED+int(fold));p=calibrated(cal,pp);z=(p>=threshold).astype(int)
            require(np.isnan(prob[te]).all(),'Duplicate external prediction');raw[te]=pp;prob[te]=p;pred[te]=z
            fold_results.append({'fold':int(fold),'train_n':len(tr),'test_n':len(te),'train_groups':len(set(groups[tr])),'test_groups':len(set(groups[te])),
                'inner_average_precision':score,'params':params,'threshold':threshold,'calibration':None if cal is None else {'intercept':float(cal.intercept_[0]),'slope':float(cal.coef_[0,0])},'metrics':metrics(y[te],p,z,w[te])})
            # Held-out permutation, only for the prespecified main logistic model. No selection follows.
            if name=='logistic' and permutation_repeats:
                baseline=float(average_precision_score(y[te],p,sample_weight=w[te]));rng=np.random.default_rng(SEED+int(fold))
                for c in features:
                    for _ in range(permutation_repeats):
                        shuffled=x.iloc[te].copy();shuffled[c]=rng.permutation(shuffled[c].to_numpy());pv=calibrated(cal,pipe.predict_proba(shuffled)[:,1])
                        importance[c].append(baseline-float(average_precision_score(y[te],pv,sample_weight=w[te])))
        require(np.isfinite(prob).all() and np.isfinite(raw).all() and np.isin(pred,[0,1]).all(),'Incomplete outer prediction')
        result[name]={'folds':fold_results,'pooled_weighted':metrics(y,prob,pred,w),'pooled_unweighted':metrics(y,prob,pred,np.ones(len(y))),
            'uncalibrated_brier':float(brier_score_loss(y,raw,sample_weight=w)), 'calibration_bins':calibration_bins(y,prob,w),'curves_fixed_grid':curves(y,prob,w),
            'subgroups':subgroup_metrics(f,y,prob,pred,w), 'permutation_importance_ap':{c:{'mean':float(np.mean(v)),'sd_across_fold_repeats':float(np.std(v))} for c,v in importance.items() if v}}
        print(f'  MODEL {name}: n={len(y)} | AP={result[name]["pooled_weighted"]["average_precision"]:.4f} | AUC={result[name]["pooled_weighted"]["roc_auc"]:.4f}',flush=True)
    return result

def survey_analysis(f,qualified):
    """Entire positive-weight base retained for domain variance."""
    out={}
    for weight in ['WTINT2YR','WTMEC2YR','WTPH2YR','WTSAF2YR']:
        a=f.loc[f[weight].gt(0)].copy();s=qualified.SurveyDesign(a[weight],a.SDMVSTRA,a.SDMVPSU)
        require(s.df==15,'Unexpected base design degrees of freedom')
        base=a.adult&a.not_known_pregnant&a.known_report
        outcomes={'diagnosed':a.diagnosed}
        if weight=='WTPH2YR':
            base=base&a.LBXGH.notna();outcomes.update({'no_report_a1c_high':~a.diagnosed&a.a1c_high,'diagnosed_or_a1c_high':a.diagnosed|a.a1c_high})
        if weight=='WTSAF2YR':
            base=base&a.both_labs;outcomes.update({'undiagnosed':~a.diagnosed&a.glycemic_flag,'total':a.diagnosed|a.glycemic_flag,
                'a1c_high':a.a1c_high,'glucose_high':a.glucose_high,'both_high':a.a1c_high&a.glucose_high,
                'a1c_only_high':a.a1c_high&~a.glucose_high,'glucose_only_high':a.glucose_high&~a.a1c_high,'discordant':a.a1c_high^a.glucose_high})
        def prop(y,d):return s.proportion(y.to_numpy(dtype=float),d.to_numpy(dtype=bool))
        overall={k:prop(y,base) for k,y in outcomes.items()};groups={}
        group_cols={'sex':a.sex,'age_group':pd.cut(a.age,[19,39,59,np.inf],labels=['20-39','40-59','60+']),
            'education':a.education,'race_ethnicity':a.RIDRETH3,'smoking':a.smoking}
        if weight!='WTINT2YR':group_cols['bmi_group']=pd.cut(a.bmi,[-np.inf,18.5,25,30,np.inf],right=False,labels=['underweight','healthy_range','overweight','obesity'])
        if weight in ('WTINT2YR','WTSAF2YR'):
            for key,values in group_cols.items():
                groups[key]={}
                for v in values.dropna().unique():
                    d=base&values.eq(v)
                    if d.sum()<30:groups[key][str(v)]={'n':int(d.sum()),'status':'SUPPRESSED_SMALL_DOMAIN'};continue
                    groups[key][str(v)]={k:prop(y,d) for k,y in outcomes.items() if k in ('diagnosed','undiagnosed','total')}
        alt=base&a.DIQ010.ne(3)
        extra={}
        if weight=='WTSAF2YR':extra={k:prop(y,base&~a.diagnosed) for k,y in outcomes.items() if k not in ('diagnosed','undiagnosed','total')}
        out[weight]={'positive_weight_base_n':len(a),'domain_n':int(base.sum()),'overall':overall,'groups':groups,
            'exclude_borderline':{k:prop(y,alt) for k,y in outcomes.items() if k in ('diagnosed','undiagnosed','total')},'conditional_no_report':extra}
        print(f'SURVEY {weight}: base={len(a)} | adult analytic={int(base.sum())}',flush=True)
    return out

def inferential(f,qualified):
    out={}
    for weight in ('WTINT2YR','WTMEC2YR'):
        a=f.loc[f[weight].gt(0)].copy();s=qualified.SurveyDesign(a[weight],a.SDMVSTRA,a.SDMVPSU)
        cols=['age','sex','education','income_ratio','smoking']+(['bmi','systolic'] if weight=='WTMEC2YR' else [])
        base=a.adult&a.not_known_pregnant&a.known_report;d=base&a[cols].notna().all(axis=1)
        terms=['intercept','age_per_10_years','female_vs_male','college_vs_less','income_ratio_per_unit','former_vs_never','current_vs_never']
        x=[np.ones(len(a)),a.age.to_numpy()/10,a.sex.eq(2).to_numpy(float),a.education.eq(5).to_numpy(float),a.income_ratio.to_numpy(),a.smoking.eq(1).to_numpy(float),a.smoking.eq(2).to_numpy(float)]
        if weight=='WTMEC2YR':terms+=['bmi_per_5_units','systolic_per_10_mmhg'];x += [a.bmi.to_numpy()/5,a.systolic.to_numpy()/10]
        x=np.column_stack(x);domain=d.to_numpy(bool);y=a.diagnosed.to_numpy(float)
        try:
            beta,cov=s.logistic(x,y,domain);df=s.domain_df(domain);resid_df=df-len(terms)+1
            require(resid_df>0 and np.linalg.matrix_rank(cov)==len(terms),'Insufficient design degrees of freedom or covariance rank')
            se=np.sqrt(np.diag(cov));require(np.isfinite(se).all() and (se>0).all(),'Invalid standard errors')
            critical=t.ppf(.975,resid_df);est=[]
            for k,b,e in zip(terms,beta,se):
                ci=np.exp([b-critical*e,b+critical*e]);require(np.isfinite(ci).all(),'Unstable confidence interval')
                est.append({'term':k,'coefficient':float(b),'design_se':float(e),'odds_ratio':float(np.exp(b)), 'ci95_t':ci.tolist(),'p_value_unadjusted':float(2*t.sf(abs(b/e),resid_df))})
            out[weight]={'status':'ESTIMATED_EXPLORATORY','n':int(d.sum()),'eligible_n':int(base.sum()),'positive_n':int(y[domain].sum()),'design_df':df,'conservative_residual_df':resid_df,'terms':est}
        except (RuntimeError,ValueError,np.linalg.LinAlgError,OverflowError) as exc:
            out[weight]={'status':'INFERENCE_NOT_QUALIFIED','n':int(d.sum()),'eligible_n':int(base.sum()),'reason':str(exc)}
        print(f'INFERENCE {weight}: {out[weight]["status"]} | n={int(d.sum())}',flush=True)
    return out

def prediction_analysis(f,save_partial=None):
    b=f.adult&f.not_known_pregnant&f.known_report
    cohorts=[('diagnosed_interview',b&f.WTINT2YR.gt(0),'diagnosed','WTINT2YR',[('B1',B1)]),
        ('diagnosed_common_mec',b&f.WTMEC2YR.gt(0),'diagnosed','WTMEC2YR',[('B1',B1),('B2',B2)]),
        ('glycemic_flag_no_report_fasting',b&~f.diagnosed&f.WTSAF2YR.gt(0)&f.both_labs,'glycemic_flag','WTSAF2YR',[('B1',B1),('B2',B2)])]
    out={}
    for label,domain,target,weight,variants in cohorts:
        a=f.loc[domain].reset_index(drop=True);outer=group_folds(a.psu_group,a.SDMVSTRA,4,SEED)
        verify_folds(outer,a[target].to_numpy(int),a.psu_group.to_numpy())
        out[label]={'n':len(a),'positive_n':int(a[target].sum()),'weight':weight,'target':target,'outer_fold_sizes':np.bincount(outer).tolist(),
            'missing_features':{c:int(a[c].isna().sum()) for c in B2},'variants':{}}
        for name,features in variants:
            print(f'COHORT {label} | {name} | n={len(a)} | positive={int(a[target].sum())}',flush=True)
            out[label]['variants'][name]={'features':features,'models':model_suite(a,features,target,weight,outer)}
            if save_partial is not None:save_partial(out)
        if len(variants)==2:
            one,two=(out[label]['variants'][k]['models'] for k in ('B1','B2'))
            out[label]['paired_delta_B2_minus_B1']={m:{k:two[m]['pooled_weighted'][k]-one[m]['pooled_weighted'][k] for k in ('average_precision','roc_auc','brier','sensitivity','specificity')} for m in one}
        if save_partial is not None:save_partial(out)
    return out

def synthetic_frame():
    rng=np.random.default_rng(SEED);n=1200
    f=pd.DataFrame({'SEQN':np.arange(n),'SDMVSTRA':np.repeat(np.arange(15),80),'SDMVPSU':np.tile(np.repeat([1,2],40),15),
        'RIDAGEYR':rng.integers(20,80,n),'RIAGENDR':rng.integers(1,3,n),'DMDEDUC2':rng.integers(1,6,n),'INDFMPIR':rng.uniform(0,5,n),
        'RIDRETH3':rng.choice([1,2,3,4,6,7],n),'RIDEXPRG':np.nan,'SMQ020':rng.integers(1,3,n),'SMQ040':rng.integers(1,4,n),
        'BMXBMI':rng.uniform(18,40,n),'BMXWAIST':rng.uniform(65,130,n),'WTINT2YR':rng.uniform(1,10,n),'WTMEC2YR':rng.uniform(1,10,n),
        'WTPH2YR':rng.uniform(1,10,n),'WTSAF2YR':rng.uniform(1,10,n),'LBXGH':rng.uniform(4.5,7.5,n),'LBXGLU':rng.uniform(75,145,n)})
    f['DIQ010']=np.where(rng.random(n)<(.08+f.RIDAGEYR/300),1,2);f.loc[::37,'DIQ010']=3
    for i in (1,2,3):f[f'BPXOSY{i}']=rng.uniform(110,170,n);f[f'BPXODI{i}']=rng.uniform(60,90,n)
    f.loc[::9,'BMXBMI']=np.nan;f.loc[::7,'INDFMPIR']=np.nan;f.loc[f.SMQ020.eq(2),'SMQ040']=np.nan
    return f

def self_test(q):
    q.synthetic_tests();f=prepare(synthetic_frame());require(f.loc[f.SMQ020.eq(2),'smoking'].eq(0).all(),'Structural skip failed')
    require(not set(B2)&{'SEQN','DIQ010','LBXGH','LBXGLU','SDMVPSU','SDMVSTRA','WTMEC2YR'},'Leakage allowlist')
    fold=group_folds(f.psu_group,f.SDMVSTRA,4,SEED);verify_folds(fold,f.diagnosed.to_numpy(int),f.psu_group.to_numpy());require(np.array_equal(fold,group_folds(f.psu_group,f.SDMVSTRA,4,SEED)),'Nonrepeatable folds')
    require(all(len(set(fold[f.SDMVSTRA.eq(h)]))==2 for h in f.SDMVSTRA.unique()),'Same-stratum PSUs coassigned')
    for features in (B1,B2):
        r=model_suite(f,features,'diagnosed','WTINT2YR',fold,GRID,permutation_repeats=1)
        json.dumps(r,allow_nan=False)
        require(all(abs(sum(v['pooled_weighted']['weighted_confusion_proportions'].values())-1)<1e-12 for v in r.values()),'Confusion reconciliation failure')
        require(all(v['pooled_weighted']['n']==len(f) for v in r.values()),'Synthetic OOF coverage failure')
    s=survey_analysis(f,q);inf=inferential(f,q);json.dumps({'survey':s,'inference':inf},allow_nan=False);require(all(v['status']=='ESTIMATED_EXPLORATORY' for v in inf.values()),'Synthetic inferential fit failure')
    require(abs(s['WTSAF2YR']['overall']['total']['estimate']-s['WTSAF2YR']['overall']['diagnosed']['estimate']-s['WTSAF2YR']['overall']['undiagnosed']['estimate'])<1e-12,'Synthetic outcome additivity')
    return ['qualified_survey_6_cases','structural_smoking_skip','predictor_allowlist','deterministic_group_folds','stratum_pair_separation','nested_cv_all_families_B1_B2','survey_domains','inferential_fit','outcome_additivity','aggregate_json_serialization','weighted_confusion_reconciliation']


def analyze(frame):
    """Deliberately refit all models; returns aggregate evidence in memory only."""
    benchmark = survey_design.benchmark(frame)
    prepared = prepare(frame)
    epidemiology = {'benchmark': benchmark, 'survey': survey_analysis(prepared, survey_design),
                    'inferential': inferential(prepared, survey_design)}
    return epidemiology, prediction_analysis(prepared)
