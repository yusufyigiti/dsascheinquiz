import json

questions = json.load(open('quiz_build/questions.json', encoding='utf-8'))
DATA = json.dumps(questions, ensure_ascii=False)

HTML = r'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DSA Klausurvorbereitung · Multiple-Choice-Quiz</title>
<style>
:root{
  --bg:#0f1420; --card:#1a2233; --card2:#222c41; --line:#2e3a52;
  --txt:#e6ecf6; --mut:#93a1bd; --accent:#4f8cff; --accent2:#3b6fd4;
  --ok:#2fbf71; --okbg:#16341f; --bad:#ff5c6c; --badbg:#3a1820;
  --warn:#f5b14c;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:var(--bg);color:var(--txt);font:16px/1.55 -apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;
  -webkit-font-smoothing:antialiased}
.wrap{max-width:860px;margin:0 auto;padding:18px 16px 80px}
h1{font-size:22px;margin:0 0 2px}
.sub{color:var(--mut);font-size:13px;margin-bottom:18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;margin-bottom:16px}
.btn{appearance:none;border:1px solid var(--line);background:var(--card2);color:var(--txt);
  padding:11px 16px;border-radius:11px;font-size:15px;cursor:pointer;transition:.12s}
.btn:hover{border-color:var(--accent)}
.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff;font-weight:600}
.btn.primary:hover{background:var(--accent2)}
.btn.ghost{background:transparent}
.row{display:flex;gap:10px;flex-wrap:wrap}
label.fld{display:block;font-size:13px;color:var(--mut);margin:14px 0 6px}
select,input{width:100%;background:var(--card2);color:var(--txt);border:1px solid var(--line);
  border-radius:10px;padding:10px 12px;font-size:15px}
.seg{display:flex;gap:8px;flex-wrap:wrap}
.seg .opt{flex:1;min-width:120px;text-align:center;padding:12px;border:1px solid var(--line);
  border-radius:11px;cursor:pointer;background:var(--card2)}
.seg .opt.sel{border-color:var(--accent);background:#1c2740;box-shadow:0 0 0 1px var(--accent) inset}
.seg .opt .t{font-weight:600}
.seg .opt .d{font-size:12px;color:var(--mut);margin-top:2px}
/* header bar */
.bar{display:flex;align-items:center;gap:12px;margin-bottom:14px;flex-wrap:wrap}
.prog{flex:1;height:8px;background:var(--card2);border-radius:99px;overflow:hidden;min-width:140px}
.prog>i{display:block;height:100%;background:var(--accent);width:0;transition:.25s}
.pill{font-size:13px;color:var(--mut);white-space:nowrap}
.pill b{color:var(--txt)}
.cat{display:inline-block;font-size:12px;color:var(--accent);background:#16213c;border:1px solid #294066;
  padding:3px 10px;border-radius:99px;margin-bottom:12px}
.q{font-size:19px;font-weight:600;margin:0 0 16px;line-height:1.45}
.q sup{font-size:.7em} .q sub{font-size:.7em}
.opts{display:flex;flex-direction:column;gap:10px}
.ans{display:flex;gap:12px;align-items:flex-start;text-align:left;padding:14px 16px;border:1px solid var(--line);
  border-radius:12px;background:var(--card2);color:var(--txt);cursor:pointer;transition:.1s;font-size:16px}
.ans:hover{border-color:var(--accent)}
.ans .k{flex:none;width:26px;height:26px;border-radius:7px;background:#2b3956;color:#cdd9ef;
  display:grid;place-items:center;font-weight:700;font-size:14px}
.ans sup{font-size:.7em} .ans sub{font-size:.7em}
.ans.correct{background:var(--okbg);border-color:var(--ok)} .ans.correct .k{background:var(--ok);color:#fff}
.ans.wrong{background:var(--badbg);border-color:var(--bad)} .ans.wrong .k{background:var(--bad);color:#fff}
.ans.dim{opacity:.55}
.ans[disabled]{cursor:default}
.fb{margin-top:14px;font-size:15px;display:none}
.fb.show{display:block}
.fb .tag{font-weight:700}
.fb.good .tag{color:var(--ok)} .fb.bad .tag{color:var(--bad)}
.slidebox{margin-top:14px}
.slidebox img{width:100%;border-radius:12px;border:1px solid var(--line);background:#fff}
.toolbar{display:flex;justify-content:space-between;gap:10px;margin-top:18px;flex-wrap:wrap}
.muted{color:var(--mut);font-size:13px}
.linkbtn{background:none;border:none;color:var(--accent);cursor:pointer;font-size:14px;padding:6px 0}
.kbd{font:12px ui-monospace,monospace;background:#202b40;border:1px solid var(--line);border-radius:5px;padding:1px 6px;color:var(--mut)}
.res-big{font-size:44px;font-weight:800;text-align:center;margin:6px 0}
.res-sub{text-align:center;color:var(--mut);margin-bottom:18px}
.catrow{display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-bottom:1px solid var(--line);font-size:14px}
.catrow:last-child{border:none}
.bar2{height:6px;background:var(--card2);border-radius:99px;width:120px;overflow:hidden;align-self:center}
.bar2>i{display:block;height:100%;background:var(--ok)}
.wrongitem{padding:12px;border:1px solid var(--line);border-radius:10px;margin-top:10px;font-size:14px}
.wrongitem .ck{color:var(--ok)} .wrongitem .cx{color:var(--bad)}
.hide{display:none!important}
.foot{text-align:center;color:var(--mut);font-size:12px;margin-top:24px}
@media(max-width:560px){.q{font-size:17px}.ans{font-size:15px}}
</style>
</head>
<body>
<div class="wrap">

<!-- START -->
<div id="start">
  <h1>🎓 DSA Klausurvorbereitung</h1>
  <div class="sub">Multiple-Choice-Fragensammlung · <span id="qcount"></span> Fragen</div>

  <div class="card">
    <div style="font-weight:600;margin-bottom:6px">Modus</div>
    <div class="seg" id="modeSeg">
      <div class="opt sel" data-mode="learn"><div class="t">📖 Lernen</div><div class="d">Sofortiges Feedback bei jeder Frage</div></div>
      <div class="opt" data-mode="exam"><div class="t">📝 Prüfung</div><div class="d">Ergebnis am Ende</div></div>
      <div class="opt" data-mode="wrong"><div class="t">🔁 Meine Fehler</div><div class="d">Vorher falsch beantwortete Fragen</div></div>
    </div>

    <label class="fld">Thema</label>
    <select id="catSel"></select>

    <div class="row" style="margin-top:14px">
      <label style="flex:1;display:flex;align-items:center;gap:8px;font-size:14px;color:var(--mut)">
        <input type="checkbox" id="shufQ" checked style="width:auto"> Fragen mischen</label>
      <label style="flex:1;display:flex;align-items:center;gap:8px;font-size:14px;color:var(--mut)">
        <input type="checkbox" id="shufO" style="width:auto"> Antworten mischen</label>
    </div>
    <label class="fld">Wie viele Fragen? (0 = alle)</label>
    <input type="number" id="limit" value="0" min="0">

    <div style="margin-top:18px"><button class="btn primary" id="startBtn" style="width:100%">Starten →</button></div>
    <div id="wrongInfo" class="muted" style="margin-top:10px"></div>
  </div>
  <div class="foot">Tipp: Antworten per Tastatur <span class="kbd">A B C D</span> oder <span class="kbd">1 2 3 4</span>, weiter mit <span class="kbd">Enter</span></div>
</div>

<!-- QUIZ -->
<div id="quiz" class="hide">
  <div class="bar">
    <button class="btn ghost" id="quitBtn" style="padding:6px 12px">‹ Beenden</button>
    <div class="prog"><i id="progBar"></i></div>
    <div class="pill"><b id="qnow">1</b>/<span id="qtot">0</span></div>
    <div class="pill">✓ <b id="scoreOk">0</b> · ✗ <b id="scoreBad">0</b></div>
  </div>
  <div class="card">
    <span class="cat" id="qcat"></span>
    <div class="q" id="qtext"></div>
    <div class="slidebox hide" id="slidebox"><img id="slideimg" alt="Originalfolie"></div>
    <div class="opts" id="qopts"></div>
    <button class="linkbtn" id="slideToggle">📄 Folie ausblenden</button>
    <div class="fb" id="fb"></div>
    <div class="toolbar">
      <span class="muted" id="hint"></span>
      <button class="btn primary hide" id="nextBtn">Weiter →</button>
    </div>
  </div>
</div>

<!-- RESULTS -->
<div id="result" class="hide">
  <h1>Ergebnisse</h1>
  <div class="card">
    <div class="res-big" id="rPct"></div>
    <div class="res-sub" id="rLine"></div>
    <div id="rCats"></div>
  </div>
  <div class="card" id="rWrongCard">
    <div style="font-weight:600;margin-bottom:4px">Falsch beantwortet</div>
    <div class="muted">Zum Wiederholen markiert.</div>
    <div id="rWrong"></div>
  </div>
  <div class="row">
    <button class="btn primary" id="retryWrong">🔁 Fehler wiederholen</button>
    <button class="btn" id="againBtn">Neu starten</button>
  </div>
</div>

</div>
<script>
const QUESTIONS = __DATA__;
const LS_WRONG = 'dsa_wrong_v1';
const $ = s => document.querySelector(s);
const loadWrong = () => { try{return new Set(JSON.parse(localStorage.getItem(LS_WRONG)||'[]'))}catch(e){return new Set()} };
const saveWrong = s => localStorage.setItem(LS_WRONG, JSON.stringify([...s]));
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}

let state = null;
let mode = 'learn';

// ---- start screen wiring ----
$('#qcount').textContent = QUESTIONS.length;
document.querySelectorAll('#modeSeg .opt').forEach(o=>o.onclick=()=>{
  document.querySelectorAll('#modeSeg .opt').forEach(x=>x.classList.remove('sel'));
  o.classList.add('sel'); mode=o.dataset.mode; refreshWrongInfo();
});
(function fillCats(){
  const cats=[...new Set(QUESTIONS.map(q=>q.category))];
  const sel=$('#catSel');
  sel.innerHTML='<option value="__all">Alle Themen ('+QUESTIONS.length+')</option>'+
    cats.map(c=>`<option value="${c.replace(/"/g,'&quot;')}">${c} (${QUESTIONS.filter(q=>q.category===c).length})</option>`).join('');
})();
function refreshWrongInfo(){
  const w=loadWrong();
  $('#wrongInfo').textContent = w.size? `Gespeicherte Fehler: ${w.size} Fragen` : '';
}
refreshWrongInfo();

$('#startBtn').onclick=()=>{
  let pool = QUESTIONS.slice();
  const cat=$('#catSel').value;
  if(cat!=='__all') pool=pool.filter(q=>q.category===cat);
  if(mode==='wrong'){const w=loadWrong(); pool=pool.filter(q=>w.has(q.id));
    if(!pool.length){alert('Keine gespeicherten Fehler. Löse zuerst im Lern- oder Prüfungsmodus.');return;}}
  if($('#shufQ').checked) pool=shuffle(pool);
  const lim=parseInt($('#limit').value)||0;
  if(lim>0) pool=pool.slice(0,lim);
  state={list:pool, i:0, ok:0, bad:0, answered:false, results:[], shufO:$('#shufO').checked};
  $('#start').classList.add('hide'); $('#result').classList.add('hide'); $('#quiz').classList.remove('hide');
  $('#qtot').textContent=pool.length;
  render();
};

function optionOrder(q){
  const keys=Object.keys(q.options).sort();
  return state.shufO? shuffle(keys): keys;
}
function render(){
  const q=state.list[state.i];
  state.answered=false; state.curOrder=optionOrder(q);
  $('#qnow').textContent=state.i+1;
  $('#progBar').style.width=(100*state.i/state.list.length)+'%';
  $('#qcat').textContent=q.category;
  // always lead with the original slide (it shows the full prompt + any diagram);
  // the A/B/C/D buttons below are for answering.
  $('#qtext').innerHTML='';
  $('#qtext').classList.add('hide');
  const box=$('#qopts'); box.innerHTML='';
  state.curOrder.forEach(k=>{
    const b=document.createElement('button');
    b.className='ans'; b.dataset.k=k;
    b.innerHTML=`<span class="k">${k}</span><span>${q.options[k]}</span>`;
    b.onclick=()=>choose(k);
    box.appendChild(b);
  });
  // slide — always shown
  const sb=$('#slidebox'), tog=$('#slideToggle');
  showSlide(q); tog.textContent='📄 Folie ausblenden';
  tog.onclick=()=>{ if(sb.classList.contains('hide')) {showSlide(q);tog.textContent='📄 Folie ausblenden';}
                    else {sb.classList.add('hide');tog.textContent='📄 Originalfolie anzeigen';} };
  const fb=$('#fb'); fb.className='fb'; fb.innerHTML='';
  $('#nextBtn').classList.add('hide');
  $('#hint').textContent='';
  $('#scoreOk').textContent=state.ok; $('#scoreBad').textContent=state.bad;
}
function showSlide(q){ $('#slideimg').src='slides/'+q.id+'.jpg'; $('#slidebox').classList.remove('hide'); }

function choose(k){
  if(state.answered) return;
  state.answered=true;
  const q=state.list[state.i], correct=q.answer;
  const right = k===correct;
  if(right) state.ok++; else state.bad++;
  // persist wrong set
  const w=loadWrong(); if(right) w.delete(q.id); else w.add(q.id); saveWrong(w);
  state.results.push({q, picked:k, right});
  $('#scoreOk').textContent=state.ok; $('#scoreBad').textContent=state.bad;
  // mark buttons
  document.querySelectorAll('#qopts .ans').forEach(b=>{
    b.setAttribute('disabled','');
    const bk=b.dataset.k;
    if(bk===correct) b.classList.add('correct');
    else if(bk===k) b.classList.add('wrong');
    else b.classList.add('dim');
  });
  if(mode!=='exam'){
    const fb=$('#fb');
    fb.classList.add('show', right?'good':'bad');
    fb.innerHTML = right? `<span class="tag">✓ Richtig!</span>`
      : `<span class="tag">✗ Falsch.</span> Richtige Antwort <b>${correct}</b>: ${q.options[correct]}`;
  }
  $('#nextBtn').classList.remove('hide');
  $('#progBar').style.width=(100*(state.i+1)/state.list.length)+'%';
}
$('#nextBtn').onclick=next;
function next(){
  if(state.i<state.list.length-1){state.i++;render();}
  else finish();
}
$('#quitBtn').onclick=()=>{ if(confirm('Beenden? Der Fortschritt geht verloren.')){location.reload();} };

function finish(){
  $('#quiz').classList.add('hide'); $('#result').classList.remove('hide');
  const tot=state.results.length, ok=state.results.filter(r=>r.right).length;
  const pct=tot?Math.round(100*ok/tot):0;
  $('#rPct').textContent=pct+'%';
  $('#rPct').style.color = pct>=80?'var(--ok)':pct>=50?'var(--warn)':'var(--bad)';
  $('#rLine').textContent=`${ok} / ${tot} richtig`;
  // per category
  const byCat={};
  state.results.forEach(r=>{const c=r.q.category;(byCat[c]=byCat[c]||{o:0,t:0}); byCat[c].t++; if(r.right)byCat[c].o++;});
  $('#rCats').innerHTML=Object.entries(byCat).sort((a,b)=>a[1].o/a[1].t-b[1].o/b[1].t).map(([c,v])=>{
    const p=Math.round(100*v.o/v.t);
    return `<div class="catrow"><span>${c}</span><span class="bar2"><i style="width:${p}%"></i></span><span class="muted">${v.o}/${v.t}</span></div>`;
  }).join('');
  const wrongs=state.results.filter(r=>!r.right);
  $('#rWrongCard').style.display = wrongs.length? '' : 'none';
  $('#rWrong').innerHTML=wrongs.map(r=>`<div class="wrongitem">
    <div style="color:var(--accent);font-size:12px">${r.q.category}</div>
    <div style="font-weight:600;margin:4px 0">${r.q.question}</div>
    <div class="cx">✗ Deine Antwort: ${r.q.options[r.picked]}</div>
    <div class="ck">✓ Richtig (${r.q.answer}): ${r.q.options[r.q.answer]}</div></div>`).join('');
  refreshWrongInfo();
}
$('#againBtn').onclick=()=>location.reload();
$('#retryWrong').onclick=()=>{
  const ids=new Set(state.results.filter(r=>!r.right).map(r=>r.q.id));
  if(!ids.size){alert('Keine Fehler 🎉');return;}
  let pool=state.list.filter(q=>ids.has(q.id));
  state={list:shuffle(pool),i:0,ok:0,bad:0,answered:false,results:[],shufO:state.shufO};
  $('#result').classList.add('hide'); $('#quiz').classList.remove('hide');
  $('#qtot').textContent=pool.length; render();
};

// keyboard
document.addEventListener('keydown',e=>{
  if($('#quiz').classList.contains('hide'))return;
  const map={a:'A',b:'B',c:'C',d:'D','1':'A','2':'B','3':'C','4':'D'};
  const k=map[e.key.toLowerCase()];
  if(k && !state.answered){ if(state.curOrder.includes(k)) choose(k); }
  else if((e.key==='Enter'||e.key===' '||e.key==='ArrowRight') && state.answered){e.preventDefault();next();}
});
</script>
</body>
</html>'''

out = HTML.replace('__DATA__', DATA)
open('quiz_build/index.html', 'w', encoding='utf-8').write(out)
print('wrote quiz_build/index.html', len(out), 'bytes')
