"""Responsibility: Estimate survey-domain proportions and logistic design covariance.
Boundaries: With-replacement Taylor linearization; not a general survey package.
"""
import numpy as np
from scipy.special import expit, logit
from scipy.stats import t
import statsmodels.api as sm

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

class SurveyDesign:
    """With-replacement, stratified ultimate-cluster Taylor covariance; no FPC or singleton-stratum adjustment."""
    def __init__(self, w, strata, psu):
        self.w = np.asarray(w, dtype=float)
        self.h = np.asarray(strata, dtype=float)
        self.j = np.asarray(psu, dtype=float)
        require(self.w.ndim==self.h.ndim==self.j.ndim==1 and len(self.w)==len(self.h)==len(self.j), 'Invalid design shape')
        require(self.w.size>0, 'Empty survey design')
        require(np.isfinite(self.w).all() and (self.w>0).all(), 'Design requires all and only positive-weight rows')
        require(np.isfinite(self.h).all() and np.isfinite(self.j).all(), 'Missing design identifiers')
        self.groups = [[(self.h==h)&(self.j==j) for j in np.unique(self.j[self.h==h])] for h in np.unique(self.h)]
        require(all(len(g)>=2 for g in self.groups), 'Singleton stratum in base design; no automatic correction')
        self.df = sum(len(g)-1 for g in self.groups)

    def domain(self, domain):
        d = np.asarray(domain)
        require(d.dtype==np.bool_ and d.shape==self.w.shape and d.any(), 'Invalid or empty domain')
        return d

    def domain_df(self, d):
        return sum(max(0, sum(bool((d & g).any()) for g in groups)-1) for groups in self.groups)

    def covariance(self, influence):
        u = np.asarray(influence, dtype=float)
        if u.ndim==1:
            u = u[:,None]
        require(u.ndim==2 and len(u)==len(self.w) and np.isfinite(u).all(), 'Invalid influence vector')
        out = np.zeros((u.shape[1],u.shape[1]))
        for groups in self.groups:
            totals = np.stack([u[g].sum(axis=0) for g in groups])
            centered = totals-totals.mean(axis=0)
            out += len(groups)/(len(groups)-1) * centered.T@centered
        return out

    def proportion(self, y, domain):
        d = self.domain(domain)
        y = np.asarray(y, dtype=float)
        require(y.shape==d.shape and np.isin(y[d],[0.,1.]).all(), 'Nonbinary or missing outcome in domain')
        w = self.w[d]; z = y[d]; denom = w.sum()
        p = float(w@z/denom)
        u = np.zeros(len(d)); u[d] = w*(z-p)/denom
        var = float(self.covariance(u)[0,0]); df = self.domain_df(d)
        require(np.isfinite(var) and var>=0, 'Invalid variance')
        se = var**.5; n = int(d.sum())
        srs_var = p*(1-p)/n
        deff = var/srs_var if srs_var>0 and var>0 else None
        effective_n = min(n, n/deff) if deff else None
        # Approximate logit-t CI, not NCHS Korn-Graubard interval.
        ci = None
        if 0<p<1 and se>0 and df>0:
            delta=t.ppf(.975,df)*se/(p*(1-p)); ci=[float(expit(logit(p)-delta)),float(expit(logit(p)+delta))]
        return {'n':n,'estimate':p,'se':se,'variance':var,'design_df':df,'base_df':self.df,'deff_srs_with_replacement':deff,'effective_n_capped':effective_n,'logit_t_ci95':ci,'reliability_screen_pass':bool(n>=30 and df>=8 and effective_n is not None and effective_n>=30 and ci is not None)}

    def logistic(self, x, y, domain):
        """Point fit via GLM; design covariance calculated separately."""
        d = self.domain(domain); x=np.asarray(x,float); y=np.asarray(y,float)
        require(x.ndim==2 and x.shape[0]==len(d) and y.shape==d.shape and np.isfinite(x[d]).all() and np.isin(y[d],[0.,1.]).all(), 'Invalid regression input')
        a=x[d]; z=y[d]; w=self.w[d]/self.w[d].mean()
        require(len(np.unique(z))==2 and np.linalg.matrix_rank(a)==a.shape[1], 'Degenerate regression design')
        fit=sm.GLM(z,a,family=sm.families.Binomial(),freq_weights=w).fit(maxiter=200,tol=1e-10)
        b=np.asarray(fit.params); p=expit(a@b)
        require(fit.converged and np.isfinite(b).all() and np.all((p>1e-8)&(p<1-1e-8)), 'Unstable logistic fit')
        score=a*(w*(z-p))[:,None]
        require(np.max(np.abs(score.sum(axis=0)))<1e-5*max(1.,float(w.sum())), 'Score equation failed')
        bread=a.T@((w*p*(1-p))[:,None]*a)
        require(np.linalg.cond(bread)<1e10,'Ill-conditioned information matrix')
        u=np.zeros_like(x); u[d]=np.linalg.solve(bread,score.T).T
        return b,self.covariance(u)

def synthetic_tests():
    # Two strata, two PSUs, one selected row per cluster; independent hand calculation.
    h=np.repeat([1,2],4); j=np.tile(np.repeat([1,2],2),2)
    d=np.tile([True,False],4); y=np.array([0,1,1,0,0,1,1,0],float)
    s=SurveyDesign(np.ones(8),h,j); r=s.proportion(y,d)
    require(abs(r['estimate']-.5)<1e-12 and abs(r['variance']-.125)<1e-12 and r['design_df']==2,'Hand-calculated domain variance failed')
    # A PSU with no domain records must contribute a zero total, not disappear.
    d2=np.array([True,False,False,False,True,False,True,False]); y2=np.array([1,np.nan,np.nan,np.nan,0,np.nan,1,np.nan]); r2=s.proportion(y2,d2)
    require(abs(r2['estimate']-2/3)<1e-12 and abs(r2['variance']-10/81)<1e-12 and r2['design_df']==1,'Empty-domain PSU test failed')
    scaled=SurveyDesign(np.ones(8)*17,h,j).proportion(y,d)
    require(np.allclose([scaled['estimate'],scaled['variance']],[r['estimate'],r['variance']],rtol=0,atol=1e-12),'Weight scaling invariance failed')
    # Saturated two-group logistic model: analytic group means, cluster totals, delta-method covariance.
    counts=np.array([[1,2],[2,3],[1,3],[2,2],[2,3],[1,2],[3,1],[1,3]])
    hh=np.repeat(np.arange(4),16); jj=np.tile(np.repeat([1,2],8),4); x0=np.tile(np.repeat([0,1],4),8)
    yy=np.concatenate([np.r_[np.ones(a),np.zeros(4-a),np.ones(b),np.zeros(4-b)] for a,b in counts]); xx=np.c_[np.ones(len(yy)),x0]
    dd=np.ones(len(yy),bool); ss=SurveyDesign(np.ones(len(yy)),hh,jj); beta,cov=ss.logistic(xx,yy,dd)
    means=counts.sum(axis=0)/32
    # Each PSU contributes four observations per group. Difference of totals in each stratum.
    diff=(counts[::2]-counts[1::2])/32
    mean_cov=diff.T@diff
    delta=np.array([[1/(means[0]*(1-means[0])),0],[-1/(means[0]*(1-means[0])),1/(means[1]*(1-means[1]))]])
    require(np.allclose(beta,[logit(means[0]),logit(means[1])-logit(means[0])],atol=1e-8,rtol=0),'Analytic logistic coefficients failed')
    require(np.allclose(cov,delta@mean_cov@delta.T,atol=1e-8,rtol=0),'Analytic logistic design covariance failed')
    try:
        SurveyDesign([1,1],[1,2],[1,1])
    except RuntimeError:
        pass
    else:
        raise RuntimeError('Singleton stratum was not rejected')
    return ['hand_calculated_domain','empty_domain_psu','weight_scaling','analytic_logistic_coefficients','analytic_logistic_covariance','singleton_rejection']

def benchmark(frame):
    require(len(frame)==11933 and frame.SEQN.is_unique and int(frame.RIDAGEYR.ge(20).sum())==7809,'Unexpected intermediate population')
    require(set(frame.DIQ010.dropna().unique()).issubset({1,2,3,7,9}), 'Unexpected diabetes response')
    require(int(frame.WTSAF2YR.gt(0).sum())==3361,'Fasting design count mismatch')
    eligible=frame.WTSAF2YR.gt(0); f=frame.loc[eligible].copy()
    s=SurveyDesign(f.WTSAF2YR,f.SDMVSTRA,f.SDMVPSU)
    require(s.df==15,'Unexpected fasting base degrees of freedom')
    # Predeclared rule: borderline is not reported diagnosed diabetes; sensitivity excludes it.
    adult=f.RIDAGEYR.ge(20); pregnant=f.RIDEXPRG.eq(1); known=f.DIQ010.isin([1,2,3]); labs=f.LBXGH.notna() & f.LBXGLU.notna()
    domain=(adult & ~pregnant & known & labs).to_numpy(dtype=bool)
    diag=f.DIQ010.eq(1).to_numpy(dtype=bool); lab=(f.LBXGH.ge(6.5)|f.LBXGLU.ge(126)).to_numpy(dtype=bool)
    outcomes={'diagnosed':diag,'undiagnosed':~diag & lab,'total':diag|lab}
    reference={'diagnosed':(11.3,1.0),'undiagnosed':(4.5,.6),'total':(15.8,1.1)}
    rows={}
    for key,y in outcomes.items():
        r=s.proportion(y,domain); ref_p,ref_se=reference[key]
        rows[key]={**r,'official_percent':ref_p,'official_se_percentage_points':ref_se,'delta_percentage_points':100*r['estimate']-ref_p,'delta_se_percentage_points':100*r['se']-ref_se,'matches_displayed_precision':bool(r['n']==2938 and abs(100*r['estimate']-ref_p)<.05000001 and abs(100*r['se']-ref_se)<.05000001)}
    alt=domain & f.DIQ010.ne(3).to_numpy(dtype=bool)
    return {'official_source':'https://www.cdc.gov/nchs/products/databriefs/db516.htm','official_n':2938,'domain_rule':'Age >=20; positive fasting weight; known nonpregnant or not recorded pregnant; DIQ010 in 1,2,3; both biomarkers present. Code 3 grouped with no reported diagnosis.','pregnancy_unknown_retained':int((domain & f.RIDEXPRG.eq(3).to_numpy(dtype=bool)).sum()),'flow':{'positive_fasting_weight':len(f),'adult':int(adult.sum()),'adult_not_known_pregnant':int((adult & ~pregnant).sum()),'valid_self_report':int((adult & ~pregnant & known).sum()),'both_labs_and_valid_report':int(domain.sum())},'results':rows,'sensitivity_exclude_borderline':{k:s.proportion(v,alt) for k,v in outcomes.items()},'benchmark_matches_all':all(x['matches_displayed_precision'] for x in rows.values()),'note':'Comparison with rounded official point estimates and SE only; no adjustment to force agreement. Logit-t CI is not the official CI. Unknown pregnancy status is retained under the predeclared rule; a difference requires review.'}
