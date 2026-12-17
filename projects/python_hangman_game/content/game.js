/* Responsibility: Hangman rules, strategies and component lifecycle.
 * Boundaries: Consume UI.i18n and theme tokens; no global preferences, navigation or persistence. */
(() => {
    'use strict';
    const alphabet = 'abcdefghijklmnopqrstuvwxyz';
    const levels = ['easy','medium','hard'];
    const strategies = ['random','frequency','adaptive','entropy'];
    const locales = {'en':'en_US','pt-BR':'pt_BR'};
    const columns = ['word','zipf_x100','difficulty_proxy','difficulty_game','draw_candidate'];
    const fold = s => s.toLowerCase().normalize('NFD').replace(/\p{Mn}/gu,'');
    function spelling(value) {
        const s = value.trim().toLowerCase().normalize('NFC'), b = fold(s);
        if (!/^\p{L}{3,20}$/u.test(s) || !/^[a-z]{3,20}$/.test(b) || [...s].length !== b.length) throw Error('invalid_word');
        return s;
    }
    function letter(value) {
        const s = value.trim().normalize('NFC'), b = fold(s);
        if (!/^\p{L}$/u.test(s) || !/^[a-z]$/.test(b)) throw Error('invalid_letter');
        return b;
    }
    class Game {
        #secret; #base; #tried = new Set(); #misses = [];
        constructor(word) { this.#secret = [...spelling(word)]; this.#base = [...fold(word.trim())]; }
        get public() { return {mask:this.#base.map(c=>this.#tried.has(c)?c:null),tried:new Set(this.#tried),misses:new Set(this.#misses)}; }
        get masked() { return this.#secret.map((c,i)=>this.#tried.has(this.#base[i])?c:'_').join(' '); }
        get won() { return this.#base.every(c=>this.#tried.has(c)); }
        get lost() { return this.#misses.length>=6; }
        get finished() { return this.won||this.lost; }
        get answer() { return this.finished?this.#secret.join(''):null; }
        guess(value) {
            if (this.finished) return 'finished';
            let c; try { c=letter(value); } catch { return 'invalid'; }
            if(this.#tried.has(c)) return 'repeated';
            this.#tried.add(c);
            if(this.#base.includes(c)) return 'hit';
            this.#misses.push(c); return 'miss';
        }
    }
    function vocabulary(payload,lang) {
        if (payload.dictionary!==locales[lang] || JSON.stringify(payload.columns)!==JSON.stringify(columns) || !Array.isArray(payload.rows) || !payload.rows.length) throw Error('invalid_schema');
        const seen=new Set(), pools=Object.fromEntries(levels.map(l=>[l,[]])), reference=[];
        for (const row of payload.rows) {
            if (!Array.isArray(row)||row.length!==5) throw Error('invalid_entry');
            const [w,z,p,g,e]=row;
            if(typeof w!=='string'||spelling(w)!==w||seen.has(w)||!Number.isInteger(z)||z<101||z>900||!levels.includes(p)||!levels.includes(g)||typeof e!=='boolean') throw Error('invalid_entry');
            seen.add(w);reference.push(w); if(e) pools[g].push(w);
        }
        return {pools,reference};
    }
    const pick=(items,rng)=>items[Math.floor(rng()*items.length)];
    class DrawSession {
        #seen=new Set();
        choose(v,lang,level,rng=Math.random) {
            const available=v.pools[level].filter(w=>!this.#seen.has(lang+':'+fold(w)));
            if(!available.length) throw Error('pool_exhausted');
            const w=pick(available,rng); this.#seen.add(lang+':'+fold(w)); return w;
        }
    }
    function gain(counts) {const positive=counts.filter(n=>n>0), total=positive.reduce((s,n)=>s+n,0);return positive.reduce((s,n)=>s-(n/total)*Math.log2(n/total),0);}
    function consistent(w,state) {return w.length===state.mask.length && [...w].every((c,i)=>(state.tried.has(c)?c:null)===state.mask[i]);}
    function presence(words) {const counts=Object.fromEntries([...alphabet].map(c=>[c,0])); for(const w of words) for(const c of new Set(w)) counts[c]++;return counts;}
    function best(chars,score) {let c=chars[0],v=score(c);for(const next of chars.slice(1)){const n=score(next);if(n[0]>v[0] || (n[0]===v[0]&&n[1]>v[1])){c=next;v=n;}}return c;}
    class Guesser {
        constructor(reference,rng=Math.random) {
            this.rng=rng; this.reference=[...new Set(reference.map(w=>fold(spelling(w))))].sort();this.frequency=presence(this.reference);this.lengths=new Map();
            for(const w of this.reference){if(!this.lengths.has(w.length))this.lengths.set(w.length,[]);this.lengths.get(w.length).push(w);}
        }
        candidates(state){return (this.lengths.get(state.mask.length)||[]).filter(w=>consistent(w,state));}
        choose(strategy,state){
            if(!strategies.includes(strategy)||state.mask.every(c=>c!==null)||state.misses.size>=6)throw Error('finished');
            const available=[...alphabet].filter(c=>!state.tried.has(c));if(!available.length)throw Error('finished');
            if(strategy==='random')return pick(available,this.rng);
            const staticChoice=()=>best(available,c=>[this.frequency[c],0]);
            if(strategy==='frequency')return staticChoice();
            const candidates=this.candidates(state);if(!candidates.length)return staticChoice();
            if(strategy==='adaptive'){const p=presence(candidates);return best(available,c=>[p[c],0]);}
            const patterns=Object.fromEntries(available.map(c=>[c,new Map()]));
            for(const w of candidates){const masks=new Map();for(let i=0;i<w.length;i++){const c=w[i];if(patterns[c])masks.set(c,(masks.get(c)||0)|(1<<i));}for(const [c,m] of masks){const p=patterns[c];p.set(m,(p.get(m)||0)+1);}}
            return best(available,c=>{const p=patterns[c],hits=[...p.values()].reduce((a,b)=>a+b,0);return [gain([...p.values(),candidates.length-hits]),hits];});
        }
    }
    // In a Node test only, export pure contracts without initializing a DOM.
    if(typeof module==='object'&&module.exports){module.exports={fold,spelling,letter,Game,vocabulary,DrawSession,Guesser,gain,consistent};return;}
    const ns='content.hangman.play.';
    function mount(root) {
        const i18n=window.UI.i18n;
        const el=(tag,attrs={},parent=root)=>{const n=document.createElement(tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);parent.append(n);return n;};
        const bind=(node,key,args={})=>i18n.bind(node,'text',ns+key,args);
        const label=(parent,key)=>{const n=el('span',{},parent);bind(n,key);return n;};
        const button=(parent,key,fn)=>{const n=el('button',{type:'button','data-hm':key},parent);bind(n,key);n.addEventListener('click',fn);return n;};
        const settings=root.querySelector('.hm-settings');
        const choice=id=>root.querySelector(`[data-hm="${id}"]`);
        const mode=choice('mode'),level=choice('level'),strategy=choice('strategy');
        const value=group=>group.querySelector('[data-ui-filter]').dataset.uiValue || group.querySelector('[aria-pressed="true"]').dataset.uiFilterValue;
        const lock=(group,disabled)=>{
            const menu=group.querySelector('details'),summary=menu.querySelector('summary');
            if(disabled)menu.open=false;
            menu.inert=disabled;summary.setAttribute('aria-disabled',String(disabled));
        };
        const secretLabel=el('label',{class:'hm-secret'},settings);label(secretLabel,'secret');
        const secret=el('input',{type:'password',autocomplete:'off',spellcheck:'false','data-hm':'secret'},secretLabel);
        let game=null,round=null,busy=false,statusKey='ready',statusArgs={};const cache=new Map(),draw=new DrawSession();
        const start=button(settings,'start',startRound);
        const info=el('div',{class:'hm-round-info'}), languageLabel=el('p',{'data-hm':'round-language'},info), status=el('p',{role:'status','aria-live':'polite','data-hm':'status'},info);
        const board=el('div',{class:'hm-board'});
        const figure=document.createElementNS('http://www.w3.org/2000/svg','svg');figure.setAttribute('viewBox','0 0 200 170');figure.setAttribute('aria-hidden','true');figure.classList.add('hm-figure');board.append(figure);
        const svg=(tag,attrs)=>{const n=document.createElementNS('http://www.w3.org/2000/svg',tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);figure.append(n);return n;};
        svg('path',{d:'M20 150 H155 M45 150 V16 H126 V32 M45 48 L77 16'});
        const parts=[svg('circle',{cx:126,cy:48,r:16}),svg('path',{d:'M126 64 V106'}),svg('path',{d:'M126 76 L102 94'}),svg('path',{d:'M126 76 L150 94'}),svg('path',{d:'M126 106 L106 135'}),svg('path',{d:'M126 106 L146 135'})];
        const wordPanel=el('div',{class:'hm-word-panel'},board);const mask=el('p',{'data-hm':'mask',class:'hm-mask'},wordPanel), errors=el('p',{'data-hm':'errors'},wordPanel), misses=el('p',{'data-hm':'misses'},wordPanel), answer=el('p',{'data-hm':'answer'},wordPanel);
        const keyboard=el('div',{class:'hm-keyboard',role:'group'});i18n.bind(keyboard,'aria-label',ns+'keyboard');
        const keys=new Map();for(const c of alphabet){const n=el('button',{type:'button','data-letter':c},keyboard);n.textContent=c.toUpperCase();n.addEventListener('click',()=>{guess(c);if(game&&!game.finished)keyboard.focus();});keys.set(c,n);}
        const next=button(root,'next',()=>{if(game&&!game.finished&&round.mode==='computer')guess(round.guesser.choose(round.strategy,game.public));});
        const note=el('p',{class:'hm-note'});bind(note,'note');
        const accentNote=el('p',{class:'hm-note','data-hm':'accent-note',hidden:''});bind(accentNote,'accent_note');
        function setStatus(key,args={}){statusKey=key;statusArgs=args;bind(status,key,args);}
        function settingsVisibility(){level.hidden=value(mode)!=='single';strategy.hidden=value(mode)!=='computer';secretLabel.hidden=value(mode)==='single';}
        function render(){
            const state=game?.public, active=!!game&&!game.finished;
            bind(languageLabel,round?'round_language':'no_round',round?{language:i18n.format(ns+(round.lang==='en'?'english':'portuguese'))}:{});
            mask.textContent=game?.masked||'—';bind(errors,'errors',{count:state?.misses.size||0});bind(misses,'misses',{letters:[...(state?.misses||[])].map(c=>c.toUpperCase()).join(' ')||'—'});
            if(game?.finished)bind(answer,'answer',{word:game.answer});else i18n.clear(answer);
            parts.forEach((p,i)=>p.toggleAttribute('hidden',i>=(state?.misses.size||0)));
            for(const [c,b] of keys){b.disabled=busy||!active||round.mode==='computer'||state.tried.has(c);b.dataset.outcome=state?.tried.has(c)?(state.misses.has(c)?'miss':'hit'):'';}
            next.hidden=!active||round.mode!=='computer';next.disabled=busy||!active;
            start.disabled=busy||active;for(const group of [mode,level,strategy])lock(group,busy||active);secret.disabled=busy||active;
            accentNote.hidden=round?.lang!=='pt-BR';
            // Separate explicit abandonment from new-round controls.
            reset.hidden=!active;reset.disabled=busy; settingsVisibility();bind(status,statusKey,statusArgs);
        }
        const reset=button(root,'reset',()=>{game=null;round=null;secret.value='';setStatus('ready');render();start.focus();});
        async function load(lang){
            if(cache.has(lang))return cache.get(lang);
            const url=new URL(lang==='en'?root.dataset.enUrl:root.dataset.ptUrl,document.baseURI);
            if(url.origin!==location.origin)throw Error('data_error');
            const response=await fetch(url,{credentials:'same-origin'});if(!response.ok)throw Error('data_error');
            const v=vocabulary(await response.json(),lang);cache.set(lang,v);return v;
        }
        async function startRound(){
            if(busy||(game&&!game.finished))return;
            const config={lang:i18n.current(),mode:value(mode),level:value(level),strategy:value(strategy)};
            let manual=secret.value;secret.value='';game=null;round=null;busy=true;setStatus('loading');render();
            try{
                let w;if(config.mode==='single')w=draw.choose(await load(config.lang),config.lang,config.level);
                else w=spelling(manual);
                manual='';if(config.mode==='computer')config.guesser=new Guesser((await load(config.lang)).reference);
                game=new Game(w);round=config;setStatus('playing');
            }catch(e){setStatus(['invalid_word','pool_exhausted'].includes(e.message)?e.message:'data_error');}
            finally{manual='';busy=false;render();if(game&&!game.finished)(config.mode==='computer'?next:keyboard).focus();}
        }
        function guess(c){if(!game||game.finished||busy)return;const outcome=game.guess(c);setStatus(game.won?'won':game.lost?'lost':outcome,{letter:fold(c).toUpperCase()});render();if(game.finished)start.focus();}
        keyboard.tabIndex=0;
        root.addEventListener('keydown',e=>{if(!game||game.finished||round.mode==='computer'||busy||e.ctrlKey||e.altKey||e.metaKey||e.isComposing||e.repeat||e.target.closest('input,textarea,[data-ui-dropdown]'))return;try{letter(e.key);}catch{return;}e.preventDefault();guess(e.key);});
        mode.addEventListener('ui:filterchange',()=>{secret.value='';settingsVisibility();});
        document.addEventListener('ui:languagechange',()=>render());
        // Theme is inherited through semantic tokens; no state mutation on theme events.
        render();settings.hidden=false;root.dataset.ready='true';
    }
    const init=()=>{for(const root of document.querySelectorAll('[data-hangman]'))if(!root.dataset.ready)mount(root);};
    if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
