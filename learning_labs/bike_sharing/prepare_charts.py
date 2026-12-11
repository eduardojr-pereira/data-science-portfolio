"""Responsibility: Prepare the Bike Sharing report's 16 declarative Plotly specifications from audited exports and canonical translations.
Boundaries: No model fitting, notebook execution, HTML rendering, shared UI, publication or writes to source datasets/outputs.
"""
import argparse
import json
from pathlib import Path

import pandas as pd

PALETTE = 'ep-muted-pastel'
BIKE_NAMES = ('composition', 'demand', 'seasonality', 'weather', 'weekday', 'corr', 'cv', 'importance', 'holdout', 'residuals', 'hourly-profile', 'hourly-heatmap', 'hourly-workday', 'hourly-cv', 'hourly-holdout', 'hourly-errors')


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2) + '\n', encoding='utf-8')


def apply_chart_presentation(specs, selected_model):
    """Resolve semantic color bindings; preserve all coordinates, estimates and intervals.

    Color scale values are supplied by the EP Brand catalog at render time.
    Numeric marker encodings duplicate an existing semantic axis; no new result is computed.
    """
    def paint(ident, palette, axis, *, bounds=None, symmetric=False, hide_labels=False, selected=False):
        if 'plot-'+ident not in specs: return
        spec=specs['plot-'+ident]
        trace=spec['figure']['data'][0]
        values=list(trace[axis])
        marker=trace.setdefault('marker', {})
        marker['color']=values
        marker['showscale']=False
        if symmetric:
            extent=max(abs(v) for v in values)
            marker.update(cmin=-extent,cmax=extent)
        elif bounds:
            marker.update(cmin=bounds[0],cmax=bounds[1])
        if selected:
            marker['pattern'] = {
                'shape': [
                    '/' if name == selected_model else ''
                    for name in trace['y']
                ]
            }
        if any(
            item['path'] == 'marker.color'
            for item in spec['colors']
        ):
            raise ValueError(
                'Unexpected categorical binding: ' + ident
            )
        spec['colors'].append({'trace':0,'path':'marker.colorscale','palette':palette})
        if hide_labels:
            trace['textposition']='none'  # Preserve translated text used by hover.
    paint('weather','nuuk','x',bounds=(1,4),hide_labels=True)
    paint('weekday','vikO','x',bounds=(0,7),hide_labels=True)
    paint('cv','nuuk','x',hide_labels=True,selected=True)
    paint('hourly-cv','nuuk','x',hide_labels=True)
    paint('importance','nuuk','x')
    paint('residuals','vik','y',symmetric=True)
    paint('hourly-errors','nuuk','y')


def unique_object(pairs):
    """Reject duplicate JSON keys instead of silently replacing authored copy."""
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Duplicate translation key: ' + key)
        result[key] = value
    return result


def load_messages(root):
    """Read the complete project dictionary; chart text is never generated here."""
    messages = json.loads((root / 'translations.json').read_text(encoding='utf-8'),
                          object_pairs_hook=unique_object)
    if (not isinstance(messages, dict) or set(messages) != {'en', 'pt-BR'}
            or any(not isinstance(values, dict) for values in messages.values())
            or set(messages['en']) != set(messages['pt-BR'])):
        raise ValueError('Invalid bilingual project dictionary')
    return messages


def chart_message(messages, ident):
    """Resolve a chart-owned static key in both locales."""
    key = 'content.bike.chart.' + ident
    if not all(isinstance(messages[locale].get(key), str)
               and messages[locale][key].strip() for locale in ('en', 'pt-BR')):
        raise ValueError('Missing or invalid chart translation: ' + key)
    return key


def prepare(root, *, names=None):
    """Return chart specs and locale dictionaries; preserve source identifiers and numerical values."""
    def csv(path, **kwargs):
        return pd.read_csv(root / path, **kwargs)
    def read(path):
        return json.loads((root / path).read_text(encoding='utf-8'))
    requested = set(BIKE_NAMES if names is None else names)
    if not requested or not requested <= set(BIKE_NAMES): raise ValueError('Unknown chart selection')
    d = csv('datasets/day.csv', parse_dates=['dteday']).sort_values('dteday')
    h = csv('datasets/hour.csv', parse_dates=['dteday'])
    p = csv('outputs/tables/holdout_predictions.csv', parse_dates=['date']).sort_values('date') if requested & {'holdout','residuals'} or names is None else None
    hp = csv('outputs/hourly/tables/hourly_holdout_predictions.csv', parse_dates=['date']).sort_values(['date','hour']) if requested & {'hourly-holdout','hourly-errors'} or names is None else None
    m = csv('outputs/tables/model_comparison.csv').sort_values('cv_mean_rmse') if 'cv' in requested or names is None else None
    hm = csv('outputs/hourly/tables/hourly_model_comparison.csv').sort_values('cv_mean_rmse') if 'hourly-cv' in requested or names is None else None
    imp = csv('outputs/tables/random_forest_feature_importance.csv').sort_values('importance', ascending=False).head(12) if 'importance' in requested or names is None else None
    def require(condition, message):
        if not condition:
            raise ValueError(message)
    selected = m.iloc[0].model if m is not None else None
    if names is None:
        dm, hrm = read('outputs/metrics.json'), read('outputs/hourly/metrics.json')
        require(len(d)==dm['data']['records'] and len(h)==hrm['hourly_rows'], 'Source row count mismatch')
        require(not d.dteday.duplicated().any() and not h.duplicated(['dteday','hr']).any(), 'Duplicate observations')
        for frame in (d,h):
            require((frame.casual+frame.registered).eq(frame.cnt).all(), 'Rider counts do not reconcile')
        require(d.set_index('dteday')[['cnt','casual','registered']].equals(h.groupby('dteday')[['cnt','casual','registered']].sum()), 'Daily/hourly mismatch')
        require(int(d.cnt.sum())==dm['data']['total_rentals'], 'Rental total mismatch')
        require(len(p)==dm['methodology']['holdout_size'] and len(hp)==hrm['holdout_rows'], 'Holdout count mismatch')
        require(not p.date.duplicated().any() and not hp.duplicated(['date','hour']).any(), 'Duplicate predictions')
        require(p.set_index('date').observed_rentals.eq(d.set_index('dteday').cnt.reindex(p.date)).all(), 'Daily observed predictions mismatch')
        require(hp.set_index(['date','hour']).observed_rentals.eq(h.set_index(['dteday','hr']).cnt.reindex(hp.set_index(['date','hour']).index)).all(), 'Hourly observed predictions mismatch')
        selected=dm['validation']['selected_model']
        require(m.iloc[0].model==selected and hm.iloc[0].model==hrm['model'], 'Selected model differs from CV minimum')
    translations=load_messages(root)
    specs={}
    used_messages=set()
    def msg(ident):
        key = chart_message(translations, ident)
        used_messages.add(key)
        return key
    def val(key): return translations['en'][key]
    def dates(series, hourly=False): return series.dt.strftime('%Y-%m-%dT%H:%M:%S' if hourly else '%Y-%m-%d').tolist()
    def chart(ident, axis=None, *, height=370, xaxis=None):
        key=msg(ident+'.title')
        layout={'height':height,'autosize':True,'title':{'text':val(key)},'margin':{'l':65,'r':24,'t':75,'b':65}}
        spec={'figure':{'data':[],'layout':layout},'translations':{'layout':{'title.text':key},'traces':[]},'colors':[],'palette':PALETTE}
        specs['plot-'+ident]=spec
        if axis: axis_title(spec,'yaxis',axis)
        if xaxis: axis_title(spec,'xaxis',xaxis)
        return spec
    def axis_title(s, axis, axis_id):
        key=msg('axis.'+axis_id)
        s['figure']['layout'].setdefault(axis,{})['title']={'text':val(key)}
        s['translations']['layout'][axis+'.title.text']=key
    def ticks(s,axis,values,keys):
        s['figure']['layout'].setdefault(axis,{}).update(tickmode='array',tickvals=list(values),ticktext=[val(k) for k in keys])
        s['translations']['layout'][axis+'.ticktext']=keys
    def trace(s,data,*,name=None,hover=None,text=None,color=None,path='marker.color'):
        i=len(s['figure']['data']); fields={}
        if name: data['name']=val(name);fields['name']=name
        if hover: data['hovertemplate']=val(hover);fields['hovertemplate']=hover
        if text: data['text']=[val(k) for k in text];fields['text']=text
        s['figure']['data'].append(data)
        if fields: s['translations']['traces'].append({'index':i,'fields':fields})
        if color is not None: s['colors'].append({'trace':i,'path':path,'palette':PALETTE,'index':color})
    def continuous(s,palette): s['colors'].append({'trace':0,'path':'colorscale','palette':palette})
    daily='rentals_per_day'; mean_daily='mean_daily_rentals'; hourly='rentals_per_hour'; hour_axis='hour_of_day'; mean_hour='mean_rentals_per_recorded_hour'
    all_r=msg('series.all'); reg=msg('series.registered'); casual=msg('series.casual'); observed=msg('series.observed'); estimated=msg('series.estimated')
    day_keys=[msg('weekday.'+str(i)) for i in range(7)]
    full_keys=[msg('weekday.full.'+str(i)) for i in range(7)]
    month_keys=[msg('month.'+str(i)) for i in range(1,13)]
    category_hover=msg('hover.category')
    count_hover=msg('hover.count')
    if 'demand' in requested:
        s=chart('demand',daily,height=420)
        for i,(col,key) in enumerate([('cnt',all_r),('registered',reg),('casual',casual)]):
            trace(s,{'type':'scatter','x':dates(d.dteday),'y':d[col].tolist(),'mode':'lines','visible':i==0,'line':{'width':1.65}},name=key,color=i,path='line.color')
        l=s['figure']['layout']; l.pop('title'); s['translations']['layout'].pop('title.text');l['margin']['t']=95
        keys=[all_r,reg,casual];l['updatemenus']=[{'buttons':[{'label':val(k),'method':'update','args':[{'visible':[j==i for j in range(3)]}]} for i,k in enumerate(keys)],'direction':'down','x':.99,'xanchor':'right','y':1.15,'yanchor':'top','showactive':True}]
        for i,k in enumerate(keys):s['translations']['layout'][f'updatemenus[0].buttons[{i}].label']=k
        ranges=[msg('range.3m'),msg('range.6m'),msg('range.all')]
        l['xaxis']={'type':'date','rangeslider':{'visible':True},'rangeselector':{'x':0,'y':1.15,'buttons':[{'count':3,'label':val(ranges[0]),'step':'month','stepmode':'backward'},{'count':6,'label':val(ranges[1]),'step':'month','stepmode':'backward'},{'step':'all','label':val(ranges[2])}]}}
        for i,k in enumerate(ranges):s['translations']['layout'][f'xaxis.rangeselector.buttons[{i}].label']=k
    d=d.assign(year=d.dteday.dt.year,month=d.dteday.dt.month)
    monthly=d.groupby(['year','month']).cnt.mean()
    if 'seasonality' in requested:
        s=chart('seasonality',mean_daily)
        for i,year in enumerate((2011,2012)):
            a=monthly.loc[year];trace(s,{'type':'scatter','x':a.index.tolist(),'y':a.tolist(),'mode':'lines+markers','name':str(year),'line':{'width':3,'dash':['solid','dash'][i]}},text=[month_keys[n-1] for n in a.index],hover=category_hover,color=[1,0][i],path='line.color')
        ticks(s,'xaxis',range(1,13),month_keys)
    if 'composition' in requested:
        s=chart('composition','recorded_rentals')
        for col,key,i in [('registered',reg,1),('casual',casual,2)]:
            a=d.groupby('year')[col].sum();trace(s,{'type':'bar','x':a.index.astype(str).tolist(),'y':a.tolist()},name=key,color=i)
        s['figure']['layout']['barmode']='stack'
    if 'weather' in requested:
        s=chart('weather',daily)
        weather=d.groupby('weathersit').cnt.agg(['mean','count']);keys=[msg('weather.'+str(i)) for i in weather.index]
        trace(s,{'type':'bar','x':weather.index.tolist(),'y':weather['mean'].tolist(),'customdata':weather[['count']].values.tolist()},text=keys,hover=count_hover);ticks(s,'xaxis',weather.index,keys)
    if 'weekday' in requested:
        s=chart('weekday',mean_daily)
        a=d.groupby('weekday').cnt.agg(['mean','count']).reindex(range(7));trace(s,{'type':'bar','x':list(range(7)),'y':a['mean'].tolist(),'customdata':a[['count']].values.tolist()},text=day_keys,hover=count_hover);ticks(s,'xaxis',range(7),day_keys)
    if 'corr' in requested:
        s=chart('corr',height=440)
        c=d[['cnt','temp','atemp','hum','windspeed','casual','registered']].corr();trace(s,{'type':'heatmap','x':c.columns.tolist(),'y':c.columns.tolist(),'z':c.values.tolist(),'zmin':-1,'zmax':1,'text':c.round(2).values.tolist(),'texttemplate':'%{text}','hovertemplate':'%{x} / %{y}: %{z:.2f}<extra></extra>'});continuous(s,'vik')
    # Stable translation IDs; independent of dictionary order.
    model_names = {
        'Polynomial ridge (degree 2)': '0',
        'Ridge regression': '1',
        'Decision tree': '2',
        'Random forest': '3',
        'SVR': '4',
        'Linear regression': '5',
        'Median baseline': '6',
        'Histogram gradient boosting': '7',
        'Ridge': '8',
    }
    def model_chart(ident,frame,axis,height):
        s=chart(ident,height=height,xaxis=axis);keys=[msg('model.'+model_names[n]) for n in frame.model]
        hover=msg('hover.cv_rmse')
        trace(s,{'type':'bar','y':frame.model.tolist(),'x':frame.cv_mean_rmse.tolist(),'orientation':'h','error_x':{'type':'data','array':frame.cv_std_rmse.tolist(),'visible':True}},text=keys,hover=hover)
        ticks(s,'yaxis',frame.model,keys);s['figure']['layout']['yaxis']['autorange']='reversed';s['figure']['layout']['margin']['l']=205
    if 'cv' in requested:
        model_chart('cv',m,'rmse_rentals_day',460)
    def holdout(ident,frame,x,axis,height):
        s=chart(ident,axis,height=height)
        for key,col,i in [(observed,'observed_rentals',0),(estimated,'estimated_rentals',2)]:
            trace(s,{'type':'scatter','x':x,'y':frame[col].tolist(),'mode':'lines','line':{'width':2 if ident=='holdout' else 1.3,'dash':'solid' if i==0 else 'dash'}},name=key,color=i,path='line.color')
        s['figure']['layout']['xaxis']={'type':'date','rangeslider':{'visible':True}}
    if 'holdout' in requested:
        holdout('holdout',p,dates(p.date),daily,370)
    if 'residuals' in requested:
        s=chart('residuals',daily)
        a=p.observed_rentals-p.estimated_rentals;hover=msg('residuals.hover');trace(s,{'type':'bar','x':dates(p.date),'y':a.tolist()},hover=hover);s['figure']['layout']['shapes']=[{'type':'line','xref':'paper','x0':0,'x1':1,'y0':0,'y1':0,'line':{'dash':'dash'}}]
    if 'importance' in requested:
        s=chart('importance',height=430,xaxis='impurity_based_importance');hover=msg('importance.hover');trace(s,{'type':'bar','y':imp.feature.tolist(),'x':imp.importance.tolist(),'orientation':'h'},hover=hover);s['figure']['layout']['yaxis']={'autorange':'reversed'};s['figure']['layout']['margin']['l']=205
    if 'hourly-profile' in requested:
        s=chart('hourly-profile',mean_hour,height=400,xaxis=hour_axis)
        a=h.groupby('hr')[['cnt','registered','casual']].mean().reindex(range(24))
        for i,(col,key) in enumerate([('cnt',all_r),('registered',reg),('casual',casual)]):trace(s,{'type':'scatter','x':list(range(24)),'y':a[col].tolist(),'mode':'lines+markers','line':{'width':2.6,'dash':['solid','dash','dot'][i]}},name=key,color=i,path='line.color')
        s['figure']['layout']['xaxis'].update(dtick=2,range=[0,23])
    if 'hourly-heatmap' in requested:
        s=chart('hourly-heatmap',height=450,xaxis=hour_axis,axis='day_of_week')
        a=h.groupby(['weekday','hr']).cnt.mean().unstack('hr').reindex(index=range(7),columns=range(24));hover=msg('heatmap.hover');bar=msg('heatmap.colorbar');trace(s,{'type':'heatmap','x':list(range(24)),'y':list(range(7)),'z':a.values.tolist(),'colorbar':{'title':{'text':val(bar)}}},hover=hover);s['translations']['traces'][0]['fields']['colorbar.title.text']=bar;continuous(s,'nuuk');ticks(s,'yaxis',range(7),full_keys);s['figure']['layout']['yaxis']['autorange']='reversed';s['figure']['layout']['xaxis']['dtick']=2
    if 'hourly-workday' in requested:
        s=chart('hourly-workday','mean_recorded_rentals',height=400,xaxis=hour_axis);a=h.groupby(['workingday','hr']).cnt.mean().unstack(0).reindex(range(24))
        for flag,i in [(1,0),(0,2)]:trace(s,{'type':'scatter','x':list(range(24)),'y':a[flag].tolist(),'mode':'lines+markers','line':{'width':2.5,'dash':'solid' if flag else 'dash'}},name=msg('workday.'+str(flag)),color=i,path='line.color')
        s['figure']['layout']['xaxis']['dtick']=2
    if 'hourly-cv' in requested:
        model_chart('hourly-cv',hm,'rmse_rentals_per_recorded_hour',350)
    if 'hourly-holdout' in requested:
        holdout('hourly-holdout',hp,dates(hp.date+pd.to_timedelta(hp.hour,unit='h'),True),hourly,440)
    if 'hourly-errors' in requested:
        s=chart('hourly-errors','mae_rentals_hour',height=350,xaxis=hour_axis);a=hp.assign(abs_error=(hp.observed_rentals-hp.estimated_rentals).abs()).groupby('hour').abs_error.mean();hover=msg('hourly-errors.hover');trace(s,{'type':'bar','x':a.index.tolist(),'y':a.tolist()},hover=hover);s['figure']['layout']['xaxis']['dtick']=2
    apply_chart_presentation(specs, selected)
    require(set(specs)=={'plot-'+name for name in requested},'Unexpected chart count')
    for ident in specs:
        title_key='content.bike.chart.'+ident.removeprefix('plot-')+'.title'
        require(title_key in translations['en'],'Missing chart title')
    if names is None:
        require(used_messages == {key for key in translations['en'] if key.startswith('content.bike.chart.')}, 'Unreferenced chart translation keys')
    return specs,translations



def notebook_extras(root, index, *, namespace=None):
    """Build notebook-only views from original inputs or the frozen analytical exports."""
    import numpy as np
    from plotly.subplots import make_subplots
    import plotly.graph_objects as go
    ns = namespace or {}
    d = ns.get('bike_data')
    if d is None: d = pd.read_csv(root/'datasets/day.csv',parse_dates=['dteday'])
    def chart(data, title, **layout):
        return {'figure':{'data':data,'layout':{'title':{'text':title},**layout}},'palette':PALETTE,'colors':[],'translations':{}}
    def scale(s, palette, path='colorscale', trace=0):
        s['colors'].append({'trace':trace,'path':path,'palette':palette}); return s
    def categorical(s, idx, path='marker.color', trace=0):
        s['colors'].append({'trace':trace,'path':path,'palette':PALETTE,'index':idx}); return s
    def subplots(fig,title):
        figure=json.loads(fig.to_json()); figure['layout'].pop('template',None); figure['layout']['title']={'text':title}
        return {'figure':figure,'palette':PALETTE,'colors':[],'translations':{}}
    if index == 11:
        s=chart([{'type':'pie','labels':['Casual','Registered'],'values':[int(d.casual.sum()),int(d.registered.sum())],'textinfo':'label+percent'}],'Share of rentals by rider type')
        # Pie colors use the canonical colorway; the adapter's supported trace bindings do not include marker.colors.
        return {'rider-share':s}
    if index == 13:
        a=d.groupby(d.dteday.dt.month).cnt.mean()
        return {'combined-months':chart([{'type':'bar','x':a.index.tolist(),'y':a.tolist()}],'Mean daily rentals by month (both years)',xaxis={'title':'Month','dtick':1},yaxis={'title':'Mean daily rentals'})}
    if index == 17:
        a=d.groupby('season').cnt.mean();s=chart([{'type':'bar','x':a.index.tolist(),'y':a.tolist(),'marker':{'color':a.index.tolist(),'cmin':1,'cmax':5,'showscale':False}}],'Mean daily rentals by season',xaxis={'tickvals':[1,2,3,4],'ticktext':['Spring','Summer','Fall','Winter']})
        return {'season-categories':scale(s,'vikO','marker.colorscale')}
    if index == 19:
        c=d[['cnt','temp','atemp','hum','windspeed','mnth','season','workingday']].corr(numeric_only=True)
        return {'selected-correlations':scale(chart([{'type':'heatmap','x':c.columns.tolist(),'y':c.columns.tolist(),'z':c.values.tolist(),'zmin':-1,'zmax':1,'texttemplate':'%{z:.2f}'}],'Selected numeric-field correlations (descriptive only)',yaxis={'autorange':'reversed'}),'vik')}
    if index == 20:
        f=make_subplots(rows=2,cols=3,subplot_titles=['Temperature','Humidity','Wind speed','Weather code','Season code','Rental count'])
        for j,name in enumerate(['temp','hum','windspeed'],1):
            f.add_trace(go.Scatter(x=d[name].tolist(),y=d.cnt.tolist(),mode='markers',marker={'opacity':.35,'size':5},showlegend=False),row=1,col=j)
            f.update_xaxes(title_text=name,row=1,col=j)
        for j,name in enumerate(['weathersit','season'],1):
            for value in sorted(d[name].unique()):
                f.add_trace(go.Box(y=d.loc[d[name]==value,'cnt'].tolist(),name=str(value),showlegend=False),row=2,col=j)
        counts,edges=np.histogram(d.cnt,bins=22)
        f.add_trace(go.Bar(x=((edges[:-1]+edges[1:])/2).tolist(),y=counts.tolist(),width=np.diff(edges).tolist(),showlegend=False),row=2,col=3)
        f.update_layout(height=720)
        return {'distributions':subplots(f,'Rental demand distributions')}
    if index == 29:
        records=ns.get('cv_records')
        if records is None: records=json.loads((root/'outputs/metrics.json').read_text())['validation']['candidate_cv']
        return {'fold-distributions':chart([{'type':'box','name':r['model'],'y':r['fold_rmse'],'boxmean':True,'showlegend':False} for r in records],'Expanding-window CV RMSE',yaxis={'title':'RMSE (daily rentals)'})}
    if index == 33:
        a=ns.get('forest_importances')
        if a is None: a=pd.read_csv(root/'outputs/tables/random_forest_feature_importance.csv')
        a=a.head(15);s=chart([{'type':'bar','orientation':'h','x':a.importance.tolist(),'y':a.feature.tolist(),'marker':{'color':a.importance.tolist(),'showscale':False}}],'Top 15 random forest feature importances',yaxis={'autorange':'reversed'},margin={'l':205})
        return {'importance-top15':scale(s,'nuuk','marker.colorscale')}
    if index == 34:
        if 'forest_estimator' not in ns: return {}  # No tree structure persisted; retain historical PNG in saved notebook.
        tree=ns['forest_estimator'].estimators_[0].tree_; features=ns['encoded_feature_names']; edges_x=[];edges_y=[]; xs=[];ys=[];labels=[];details=[]
        def walk(node,depth,x,width):
            xs.append(x);ys.append(-depth);f=int(tree.feature[node]);l=int(tree.children_left[node]);r=int(tree.children_right[node])
            labels.append(f'{features[f]} ≤ {tree.threshold[node]:.3g}' if f>=0 else 'Leaf')
            details.append(f'Samples: {int(tree.n_node_samples[node])}<br>Value: {float(tree.value[node].ravel()[0]):.3f}<br>Impurity: {tree.impurity[node]:.3g}')
            if depth<2 and l>=0:
                for child,child_x in [(l,x-width),(r,x+width)]:
                    edges_x.extend([x,child_x,None]);edges_y.extend([-depth,-depth-1,None]);walk(child,depth+1,child_x,width/2)
        walk(0,0,0,2)
        return {'forest-tree':chart([{'type':'scatter','mode':'lines','x':edges_x,'y':edges_y,'hoverinfo':'skip','showlegend':False},{'type':'scatter','mode':'markers+text','x':xs,'y':ys,'text':labels,'textposition':'top center','hovertext':details,'hoverinfo':'text','showlegend':False}],'Illustrative random forest tree (first three levels)',xaxis={'visible':False},yaxis={'visible':False},height=560)}
    if index == 54:
        a=pd.read_csv(root/'outputs/hourly/tables/hourly_holdout_predictions.csv').head(168)
        s=chart([{'type':'scatter','mode':'lines','x':list(range(len(a))),'y':a.observed_rentals.tolist(),'name':'Observed'},{'type':'scatter','mode':'lines','x':list(range(len(a))),'y':a.estimated_rentals.tolist(),'name':'Estimated','line':{'dash':'dash'}}],'Hourly holdout — first 168 recorded rows',xaxis={'title':'Successive recorded hourly rows'},yaxis={'title':'Rentals'})
        categorical(s,0,'line.color',0);categorical(s,2,'line.color',1);return {'hourly-first-168':s}
    return {}


def render_section(root, index, names, namespace):
    from plotly_notebook import display_chart
    result, _ = prepare(root, names=names) if names else ({}, {})
    for ident, chart in result.items(): display_chart(root,ident,chart)
    for ident, chart in notebook_extras(root,index,namespace=namespace).items(): display_chart(root,ident,chart)
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path,default=Path(__file__).resolve().parent)
    parser.add_argument('--output', type=Path,required=True,help='New external candidate directory; never the source project')
    args=parser.parse_args();root=args.project.resolve(strict=True);out=args.output.resolve()
    repository = next(
        (parent for parent in (root, *root.parents)
         if (parent / '.git').exists()),
        root,
    )
    if out.exists() or out.is_relative_to(repository):
        raise SystemExit(
            'Output must be a new directory outside the source repository'
        )
    specs,messages=prepare(root)
    (out/'content/charts').mkdir(parents=True)
    for ident, spec in specs.items():
        write_json(out / 'content/charts' / (ident.replace('-', '_') + '.json'), spec)
    write_json(out/'translations.json',messages)
    print(f'Prepared {len(specs)} specifications and the complete canonical dictionary ({len(messages["en"])} bilingual keys); source files unchanged')

if __name__=='__main__':
    main()
