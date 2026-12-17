/* Responsibility: Local Iris prediction and accessible controls.
 * Boundaries: No training, network inference, global preference state or storage. */
(function(rootScope) {
  'use strict';
  const vector = (v,n,check=Number.isFinite) => Array.isArray(v) && v.length===n && Array.from(v).every(check);
  const classes=['setosa','versicolor','virginica'];
  const features=['sepal_length','sepal_width','petal_length','petal_width'];
  function validMeasurements(model,values) {
    return vector(values,4,(v,i)=>Number.isFinite(v)&&v>=model.bounds[i][0]&&v<=model.bounds[i][1]);
  }
  function predict(model, values) {
    if (!model || model.schema_version!==1 || !vector(model.classes,3,(v,i)=>v===classes[i]) ||
        !vector(model.features,4,(v,i)=>v===features[i]) || !vector(model.mean,4) ||
        !vector(model.scale,4,v=>Number.isFinite(v)&&v>0) || !vector(model.coef,3,row=>vector(row,4)) ||
        !vector(model.intercept,3) || !vector(model.bounds,4,b=>vector(b,2)&&b[0]<b[1]) ||
        !validMeasurements(model,model.example)) throw new RangeError('Invalid model');
    if (!validMeasurements(model,values)) throw new RangeError('Invalid measurements');
    const z = values.map((v,i)=>(v-model.mean[i])/model.scale[i]);
    const scores = model.coef.map((row,i)=>row.reduce((s,w,j)=>s+w*z[j],model.intercept[i]));
    if (!vector(z,4) || !vector(scores,3)) throw new RangeError('Invalid scores');
    const max = Math.max(...scores), exp = scores.map(s=>Math.exp(s-max)), total=exp.reduce((a,b)=>a+b,0);
    const probabilities=exp.map(v=>v/total);
    if (!vector(probabilities,3,v=>Number.isFinite(v)&&v>=0&&v<=1) || Math.abs(probabilities.reduce((a,b)=>a+b,0)-1)>1e-12) throw new RangeError('Invalid probabilities');
    return {index:probabilities.indexOf(Math.max(...probabilities)),probabilities};
  }
  if (typeof module === 'object' && module.exports) module.exports={predict};
  if (typeof document === 'undefined') return;
  const ns='content.iris.lab.';
  function mount(root) {
    if(root.dataset.ready) return;
    root.dataset.ready='true';
    const i18n=rootScope.UI.i18n;
    const el=(tag,parent,attrs={})=>{const n=document.createElement(tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);parent.append(n);return n;};
    const bind=(n,key)=>i18n.bind(n,'text',ns+key);
    const status=el('p',root,{role:'status'});bind(status,'loading');
    fetch(root.dataset.modelUrl,{credentials:'same-origin'}).then(r=>{if(!r.ok)throw Error('Model unavailable');return r.json();}).then(model=>{
      predict(model,model.example);
      status.remove();
      const controls=el('div',root,{class:'iris-lab-controls'}), inputs=[], readings=[];
      features.forEach((name,i)=>{
        const field=el('div',controls,{class:'iris-lab-field'}), id='iris-lab-'+name;
        const label=el('label',field,{for:id});bind(label,name);
        const reading=el('output',field,{for:id});readings.push(reading);
        const input=el('input',field,{id,type:'range',min:model.bounds[i][0],max:model.bounds[i][1],step:'0.1',value:model.example[i]}); inputs.push(input);
        input.addEventListener('input',render);
      });
      const reset=el('button',root,{type:'button'});bind(reset,'reset');reset.addEventListener('click',()=>{inputs.forEach((n,i)=>n.value=model.example[i]);render();});
      const result=el('div',root,{class:'iris-lab-result','aria-live':'polite','aria-atomic':'true'});
      const title=el('p',result);bind(title,'prediction');const species=el('strong',result);
      const rows=model.classes.map(name=>{const row=el('div',result,{class:'iris-lab-row'});const label=el('span',row);label.textContent='Iris '+name;const meter=el('meter',row,{min:'0',max:'1','aria-label':'Iris '+name});const value=el('span',row);return {meter,value};});
      const note=el('p',root,{class:'iris-lab-note'});bind(note,'note');
      function render(){const values=inputs.map(n=>Number(n.value));const prediction=predict(model,values), locale=i18n.current();const fmt=new Intl.NumberFormat(locale,{minimumFractionDigits:1,maximumFractionDigits:1});values.forEach((v,i)=>{readings[i].textContent=fmt.format(v)+' cm';inputs[i].setAttribute('aria-valuetext',readings[i].textContent);});species.textContent='Iris '+model.classes[prediction.index];rows.forEach((row,i)=>{row.meter.value=prediction.probabilities[i];row.value.textContent=fmt.format(100*prediction.probabilities[i])+'%';});}
      document.addEventListener('ui:languagechange',render);render();
    }).catch(()=>{root.replaceChildren();const error=el('p',root,{role:'status'});bind(error,'unavailable');});
  }
  const init=()=>document.querySelectorAll('[data-iris-lab]').forEach(mount);
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})(typeof window==='undefined'?globalThis:window);
