"""Responsibility: Prepare the Bike Sharing report's 16 declarative Plotly specifications from audited exports and canonical translations.
Boundaries: No model fitting, notebook execution, HTML rendering, shared UI, publication or writes to source datasets/outputs.
"""
import argparse
import json
from pathlib import Path

import pandas as pd

PALETTE = 'ep-muted-pastel'


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2) + '\n', encoding='utf-8')


def apply_chart_presentation(specs, selected_model):
    """Resolve semantic color bindings; preserve all coordinates, estimates and intervals.

    Color scale values are supplied by the EP Brand catalog at render time.
    Numeric marker encodings duplicate an existing semantic axis; no new result is computed.
    """
    def paint(ident, palette, axis, *, bounds=None, symmetric=False, hide_labels=False, selected=False):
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
    paint('weather','nuuk','x',bounds=(1,4))
    paint('weekday','vikO','x',bounds=(0,7))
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


def prepare(root):
    """Return chart specs and locale dictionaries; preserve source identifiers and numerical values."""
    def csv(path, **kwargs):
        return pd.read_csv(root / path, **kwargs)
    def read(path):
        return json.loads((root / path).read_text(encoding='utf-8'))
    d = csv('datasets/day.csv', parse_dates=['dteday']).sort_values('dteday')
    h = csv('datasets/hour.csv', parse_dates=['dteday'])
    p = csv('outputs/tables/holdout_predictions.csv', parse_dates=['date']).sort_values('date')
    hp = csv('outputs/hourly/tables/hourly_holdout_predictions.csv', parse_dates=['date']).sort_values(['date','hour'])
    m = csv('outputs/tables/model_comparison.csv').sort_values('cv_mean_rmse')
    hm = csv('outputs/hourly/tables/hourly_model_comparison.csv').sort_values('cv_mean_rmse')
    imp = csv('outputs/tables/random_forest_feature_importance.csv').sort_values('importance', ascending=False).head(12)
    dm, hrm = read('outputs/metrics.json'), read('outputs/hourly/metrics.json')
    def require(condition, message):
        if not condition:
            raise ValueError(message)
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
        spec={'figure':{'data':[],'layout':layout},'translations':{'layout':{'title.text':key},'traces':[]},'colors':[],'palette':PALETTE,'config':{'responsive':True,'displaylogo':False}}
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
    s=chart('seasonality',mean_daily)
    for i,year in enumerate((2011,2012)):
        a=monthly.loc[year];trace(s,{'type':'scatter','x':a.index.tolist(),'y':a.tolist(),'mode':'lines+markers','name':str(year),'line':{'width':3,'dash':['solid','dash'][i]}},text=[month_keys[n-1] for n in a.index],hover=category_hover,color=[1,0][i],path='line.color')
    ticks(s,'xaxis',range(1,13),month_keys)
    s=chart('composition','recorded_rentals')
    for col,key,i in [('registered',reg,1),('casual',casual,2)]:
        a=d.groupby('year')[col].sum();trace(s,{'type':'bar','x':a.index.astype(str).tolist(),'y':a.tolist()},name=key,color=i)
    s['figure']['layout']['barmode']='stack'
    s=chart('weather',daily)
    weather=d.groupby('weathersit').cnt.agg(['mean','count']);keys=[msg('weather.'+str(i)) for i in weather.index]
    trace(s,{'type':'bar','x':weather.index.tolist(),'y':weather['mean'].tolist(),'customdata':weather[['count']].values.tolist()},text=keys,hover=count_hover);ticks(s,'xaxis',weather.index,keys)
    s=chart('weekday',mean_daily)
    a=d.groupby('weekday').cnt.agg(['mean','count']).reindex(range(7));trace(s,{'type':'bar','x':list(range(7)),'y':a['mean'].tolist(),'customdata':a[['count']].values.tolist()},text=day_keys,hover=count_hover);ticks(s,'xaxis',range(7),day_keys)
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
    model_chart('cv',m,'rmse_rentals_day',460)
    def holdout(ident,frame,x,axis,height):
        s=chart(ident,axis,height=height)
        for key,col,i in [(observed,'observed_rentals',0),(estimated,'estimated_rentals',2)]:
            trace(s,{'type':'scatter','x':x,'y':frame[col].tolist(),'mode':'lines','line':{'width':2 if ident=='holdout' else 1.3,'dash':'solid' if i==0 else 'dash'}},name=key,color=i,path='line.color')
        s['figure']['layout']['xaxis']={'type':'date','rangeslider':{'visible':True}}
    holdout('holdout',p,dates(p.date),daily,370)
    s=chart('residuals',daily)
    a=p.observed_rentals-p.estimated_rentals;hover=msg('residuals.hover');trace(s,{'type':'bar','x':dates(p.date),'y':a.tolist()},hover=hover);s['figure']['layout']['shapes']=[{'type':'line','xref':'paper','x0':0,'x1':1,'y0':0,'y1':0,'line':{'dash':'dash'}}]
    s=chart('importance',height=430,xaxis='impurity_based_importance');hover=msg('importance.hover');trace(s,{'type':'bar','y':imp.feature.tolist(),'x':imp.importance.tolist(),'orientation':'h'},hover=hover);s['figure']['layout']['yaxis']={'autorange':'reversed'};s['figure']['layout']['margin']['l']=205
    s=chart('hourly-profile',mean_hour,height=400,xaxis=hour_axis)
    a=h.groupby('hr')[['cnt','registered','casual']].mean().reindex(range(24))
    for i,(col,key) in enumerate([('cnt',all_r),('registered',reg),('casual',casual)]):trace(s,{'type':'scatter','x':list(range(24)),'y':a[col].tolist(),'mode':'lines+markers','line':{'width':2.6,'dash':['solid','dash','dot'][i]}},name=key,color=i,path='line.color')
    s['figure']['layout']['xaxis'].update(dtick=2,range=[0,23])
    s=chart('hourly-heatmap',height=450,xaxis=hour_axis,axis='day_of_week')
    a=h.groupby(['weekday','hr']).cnt.mean().unstack('hr').reindex(index=range(7),columns=range(24));hover=msg('heatmap.hover');bar=msg('heatmap.colorbar');trace(s,{'type':'heatmap','x':list(range(24)),'y':list(range(7)),'z':a.values.tolist(),'colorbar':{'title':{'text':val(bar)}}},hover=hover);s['translations']['traces'][0]['fields']['colorbar.title.text']=bar;continuous(s,'nuuk');ticks(s,'yaxis',range(7),full_keys);s['figure']['layout']['yaxis']['autorange']='reversed';s['figure']['layout']['xaxis']['dtick']=2
    s=chart('hourly-workday','mean_recorded_rentals',height=400,xaxis=hour_axis);a=h.groupby(['workingday','hr']).cnt.mean().unstack(0).reindex(range(24))
    for flag,i in [(1,0),(0,2)]:trace(s,{'type':'scatter','x':list(range(24)),'y':a[flag].tolist(),'mode':'lines+markers','line':{'width':2.5,'dash':'solid' if flag else 'dash'}},name=msg('workday.'+str(flag)),color=i,path='line.color')
    s['figure']['layout']['xaxis']['dtick']=2
    model_chart('hourly-cv',hm,'rmse_rentals_per_recorded_hour',350)
    holdout('hourly-holdout',hp,dates(hp.date+pd.to_timedelta(hp.hour,unit='h'),True),hourly,440)
    s=chart('hourly-errors','mae_rentals_hour',height=350,xaxis=hour_axis);a=hp.assign(abs_error=(hp.observed_rentals-hp.estimated_rentals).abs()).groupby('hour').abs_error.mean();hover=msg('hourly-errors.hover');trace(s,{'type':'bar','x':a.index.tolist(),'y':a.tolist()},hover=hover);s['figure']['layout']['xaxis']['dtick']=2
    apply_chart_presentation(specs, selected)
    require(len(specs)==16,'Unexpected chart count')
    for ident in specs:
        title_key='content.bike.chart.'+ident.removeprefix('plot-')+'.title'
        require(title_key in translations['en'],'Missing chart title')
    require(used_messages == {key for key in translations['en'] if key.startswith('content.bike.chart.')}, 'Unreferenced chart translation keys')
    return specs,translations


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
    for ident,spec in specs.items():write_json(out/'content/charts'/f'{ident}.json',spec)
    write_json(out/'translations.json',messages)
    print(f'Prepared {len(specs)} specifications and the complete canonical dictionary ({len(messages["en"])} bilingual keys); source files unchanged')

if __name__=='__main__':
    main()
