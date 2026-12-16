# Disposable step-by-step presentation

On a manual request, turn an **existing** Mermaid diagram into a single-file HTML/SVG presentation with previous/next narration and drawn-stroke animation. Use SVG stroke-dasharray growth, not simulated ink filling. Do not redesign the input diagram; the Spec source remains authoritative.

Load mermaid.js from a CDN (network required), render SVG, then animate paths. Mark the presentation **throwaway**: it is not committed, added to CI, or maintained as a test.

Split by semantics rather than coordinates: a flowchart step is a main-chain segment, branch, or subgraph; a sequence step is a message or a whole alt/loop block. Add one explanatory sentence per step.

The template uses rendered node IDs like `g-flowchart-<nodeId>-<n>` and edge `data-id="L_<from>_<to>_0"`. Initially apply step-hidden; reveal each step and use getTotalLength() to set `--len` for drawing animation. Keep subgraph containers visible. Replace SRC and STEPS in the template:

```html
<!DOCTYPE html>
<html lang="zh">
<head>
<meta charset="utf-8">
<title>手绘分步演示</title>
<style>
  body { background:#F5EBD7; font-family:"Segoe Print","Comic Sans MS","PingFang SC",cursive,sans-serif; margin:0; padding:20px; }
  #controls { margin:12px 0; }
  button { font-size:16px; padding:6px 16px; margin-right:8px; cursor:pointer;
           background:#fff; border:2px solid #5a4a3a; border-radius:8px; font-family:inherit; }
  button:hover { background:#f0e6d2; }
  #caption { margin:12px 0; font-size:19px; min-height:28px; color:#3a2f26; }
  #progress { color:#8a7a6a; font-size:14px; }
  @keyframes draw { to { stroke-dashoffset: 0; } }
  .drawing {
    stroke-dasharray: var(--len, 600);
    stroke-dashoffset: var(--len, 600);
    animation: draw 0.85s ease-in-out forwards;
  }
  .fade-in { animation: fadein 0.4s ease forwards; }
  @keyframes fadein { from { opacity:0; } to { opacity:1; } }
  .step-hidden { visibility: hidden; }
  .step-shown { visibility: visible; }
</style>
</head>
<body>
<div id="controls">
  <button id="prev">← 上一步</button>
  <button id="next">下一步 →</button>
  <button id="restart">重播</button>
  <span id="progress"></span>
</div>
<div id="caption">点「下一步」开始</div>
<div id="diagram"></div>

<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
<script>
const SRC = `<MERMAID_图源>`;
// 每步：nodes=本步出现的节点 id，edges=[[from,to]]，text=旁白（按语义顺序）
const STEPS = [ /* { nodes:["a"], edges:[["a","b"]], text:"..." } */ ];
let cur = -1;
const diagram = document.getElementById('diagram');
const caption = document.getElementById('caption');
const progress = document.getElementById('progress');

function edgeSel(f,t){ return `[data-id^="L_${f}_${t}_"], path[class*="L_${f}_${t}_"]`; }
function nodeEls(id){ return document.querySelectorAll(`[id*="flowchart-${id}-"]`); }
function setLen(el){ try{ if(el.getTotalLength) el.style.setProperty('--len', el.getTotalLength()); }catch(e){ el.style.setProperty('--len',600); } }
function paintables(scope){ return scope.querySelectorAll('path, line, polyline, rect, circle, ellipse, polygon'); }
function showStep(i, animate){
  const s = STEPS[i];
  s.nodes.forEach(id=> nodeEls(id).forEach(g=>{
    g.classList.remove('step-hidden'); g.classList.add('step-shown');
    if(animate){
      paintables(g).forEach(p=>{ setLen(p); p.classList.remove('drawing'); void p.getBoundingClientRect(); p.classList.add('drawing'); });
      g.classList.remove('fade-in'); void g.getBoundingClientRect(); g.classList.add('fade-in');
    }
  }));
  (s.edges||[]).forEach(([f,t])=> document.querySelectorAll(edgeSel(f,t)).forEach(e=>{
    e.classList.remove('step-hidden'); e.classList.add('step-shown');
    if(e.parentElement){ e.parentElement.classList.remove('step-hidden'); e.parentElement.classList.add('step-shown'); }
    if(animate){ setLen(e); e.classList.remove('drawing'); void e.getBoundingClientRect(); e.classList.add('drawing'); }
  }));
}
function hideAll(){
  STEPS.forEach(s=>{
    s.nodes.forEach(id=> nodeEls(id).forEach(g=>{ g.classList.add('step-hidden'); g.classList.remove('step-shown','drawing','fade-in'); }));
    (s.edges||[]).forEach(([f,t])=> document.querySelectorAll(edgeSel(f,t)).forEach(e=>{ e.classList.add('step-hidden'); e.classList.remove('step-shown','drawing'); }));
  });
}
function render(){
  progress.textContent = (cur+1) + ' / ' + STEPS.length;
  caption.textContent = cur>=0 ? STEPS[cur].text : '点「下一步」开始';
}
function next(){ if(cur < STEPS.length-1){ cur++; showStep(cur, true); render(); } }
function prev(){ if(cur>=0){ hideAll(); cur--; for(let k=0;k<=cur;k++) showStep(k,false); render(); } }
function restart(){ hideAll(); cur=-1; render(); }

(async ()=>{
  mermaid.initialize({ startOnLoad:false, theme:'neutral', flowchart:{ htmlLabels:true } });
  const { svg } = await mermaid.render('g', SRC);
  diagram.innerHTML = svg;
  hideAll(); render();
  document.getElementById('next').onclick = next;
  document.getElementById('prev').onclick = prev;
  document.getElementById('restart').onclick = restart;
})();
</script>
</body>
</html>
```

Prefer the ready-to-use CDN; inline Mermaid only for fully offline targets and explain the larger file. Keep each animation at most one second and the overall sequence manageable, generally at most 12 steps. Before delivery, run it in a browser and verify drawing, previous/next navigation, and synchronized narration (e.g. with the available browser/Playwright tooling). The original Spec Mermaid remains the sole source; HTML is a regenerable review aid.
