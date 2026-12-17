"""Trilingual page for ARA 1338 (EN default, PT, ES) — mint verse graph."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1338 — Poetry Explorer</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:Georgia,'Times New Roman',serif;background:radial-gradient(900px 520px at 8% -10%,#064e3b,transparent),radial-gradient(820px 520px at 112% 112%,#065f46,transparent),#03120c;color:#ecfdf5}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);border:1px solid rgba(110,231,183,.35);border-radius:999px;padding:6px;backdrop-filter:blur(12px);font-family:system-ui,sans-serif}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#a7f3d0;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#34d399,#6ee7b7);color:#022c22}
h1{font-size:clamp(32px,5vw,54px);margin:18px 0 4px;font-style:italic}.sub{color:#a7d7c0;max-width:740px;line-height:1.6}
.grid{display:grid;grid-template-columns:1.3fr 1fr;gap:18px;margin-top:22px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(110,231,183,.28);border-radius:28px;padding:22px;backdrop-filter:blur(14px)}
.edge{stroke:#34d399;opacity:.5}.edge.hot{stroke:#6ee7b7;opacity:1}.edge.dim{opacity:.08}
.node{cursor:pointer}.node circle{fill:#6ee7b7;stroke:#fff;stroke-width:2}
.node text{fill:#ecfdf5;font:600 13px system-ui,sans-serif}.node.dim{opacity:.25}
.node.sel circle{fill:#34d399;stroke:#a7f3d0;stroke-width:4}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:14px;font-family:system-ui,sans-serif}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(110,231,183,.25);border-radius:20px;padding:16px}
.kpi b{font-size:30px;display:block;color:#6ee7b7}.kpi span{color:#a7d7c0;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.ficha{padding:13px 16px;border-radius:16px;background:rgba(255,255,255,.06);margin-top:9px;cursor:pointer;border:1px solid transparent}
.ficha.sel{border-color:#34d399}.ficha .verse{font-style:italic;color:#a7f3d0}
.ficha small{color:#8fc9ae;font-family:system-ui,sans-serif}
.curio{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;padding:11px 15px;border-radius:15px;background:rgba(52,211,153,.12);margin-top:9px;font-family:system-ui,sans-serif}
select,textarea{border-radius:14px;border:1px solid rgba(110,231,183,.4);background:#04170f;color:#ecfdf5;padding:11px;font-family:system-ui,sans-serif;max-width:100%}
textarea{width:100%;min-height:120px;font-family:monospace}
.row{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#34d399,#6ee7b7);color:#022c22;cursor:pointer;font-family:system-ui,sans-serif}
.note{color:#93c5ab;font-size:14px;line-height:1.6;margin-top:16px;font-family:system-ui,sans-serif}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1338</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="graph"></h2>
<svg id="svg" viewBox="0 0 640 480" style="width:100%;height:auto" role="img"></svg>
<p class="note" data-i18n="graphhint"></p>
<h2 data-i18n="pathfinder"></h2>
<div class="row"><label data-i18n="fromlbl"></label><select id="fromsel"></select>
<label data-i18n="tolbl"></label><select id="tosel"></select>
<button class="btn" id="find" data-i18n="findpath"></button></div>
<p id="pathout" class="note"></p></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="poems"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="links"></span><b id="k-edges">–</b></div>
<div class="kpi"><span data-i18n="clusters"></span><b id="k-clusters">–</b></div>
<div class="kpi"><span data-i18n="bridge"></span><b id="k-bridge" style="font-size:19px">–</b></div></div>
<h2 data-i18n="curiosities"></h2><div id="curios"></div>
<h2 data-i18n="cards"></h2><div id="cards"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="explore" style="margin-top:12px"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Poetry Explorer",subtitle:"A mint-lit graph of poems linked by shared themes and images — find the bridge poem, the tightest clusters and the shortest path between two verses, private and offline.",graph:"Verse graph",graphhint:"Click a poem to light up its strongest neighbours; line thickness is the link weight (2 per shared theme, 1 per shared image).",indicators:"Anthology indicators",poems:"Poems",links:"Links",clusters:"Clusters",bridge:"Bridge poem",curiosities:"Curiosities from the data",toptheme:"Most connected theme",farthest:"Farthest pair",strongest:"Strongest link",pathfinder:"Shortest path between poems",fromlbl:"From",tolbl:"To",findpath:"Find path",cards:"Poem cards",try:"Explore your anthology",tryhint:"Paste JSON like the example ({\\"poems\\":[{\\"title\\":...,\\"themes\\":[...],\\"images\\":[...]}]}) and explore locally.",explore:"Explore",limits:"Honest limits: connections are simple heuristics over the themes and images you provide, not literary criticism; the demo anthology is fictional.",ok:"Graph updated.",err:"Invalid JSON or poems.",degree:"weighted degree",centrality:"centrality",cluster:"cluster",neighbors:"neighbours",themes:"themes",images:"images",hops:"hops",nopath:"No path connects these poems."},
pt:{title:"Explorador de Poesia",subtitle:"Um grafo verde-menta de poemas ligados por temas e imagens compartilhados — encontre o poema-ponte, os clusters mais fechados e o caminho mais curto entre dois versos, privado e offline.",graph:"Grafo de versos",graphhint:"Clique num poema para acender seus vizinhos mais fortes; a espessura da linha é o peso da ligação (2 por tema compartilhado, 1 por imagem compartilhada).",indicators:"Indicadores da antologia",poems:"Poemas",links:"Ligações",clusters:"Clusters",bridge:"Poema-ponte",curiosities:"Curiosidades dos dados",toptheme:"Tema mais conectado",farthest:"Par mais distante",strongest:"Ligação mais forte",pathfinder:"Caminho mais curto entre poemas",fromlbl:"De",tolbl:"Até",findpath:"Achar caminho",cards:"Fichas de poemas",try:"Explore sua antologia",tryhint:"Cole JSON como o exemplo ({\\"poems\\":[{\\"title\\":...,\\"themes\\":[...],\\"images\\":[...]}]}) e explore localmente.",explore:"Explorar",limits:"Limites honestos: as conexões são heurísticas simples sobre os temas e imagens que você fornece, não crítica literária; a antologia da demo é fictícia.",ok:"Grafo atualizado.",err:"JSON ou poemas inválidos.",degree:"grau ponderado",centrality:"centralidade",cluster:"cluster",neighbors:"vizinhos",themes:"temas",images:"imagens",hops:"saltos",nopath:"Nenhum caminho liga esses poemas."},
es:{title:"Explorador de Poesía",subtitle:"Un grafo verde menta de poemas enlazados por temas e imágenes compartidos — encuentra el poema puente, los clústeres más cerrados y el camino más corto entre dos versos, privado y sin conexión.",graph:"Grafo de versos",graphhint:"Haz clic en un poema para encender sus vecinos más fuertes; el grosor de la línea es el peso del enlace (2 por tema compartido, 1 por imagen compartida).",indicators:"Indicadores de la antología",poems:"Poemas",links:"Enlaces",clusters:"Clústeres",bridge:"Poema puente",curiosities:"Curiosidades de los datos",toptheme:"Tema más conectado",farthest:"Par más distante",strongest:"Enlace más fuerte",pathfinder:"Camino más corto entre poemas",fromlbl:"Desde",tolbl:"Hasta",findpath:"Buscar camino",cards:"Fichas de poemas",try:"Explora tu antología",tryhint:"Pega JSON como el ejemplo ({\\"poems\\":[{\\"title\\":...,\\"themes\\":[...],\\"images\\":[...]}]}) y explora localmente.",explore:"Explorar",limits:"Límites honestos: las conexiones son heurísticas simples sobre los temas e imágenes que aportas, no crítica literaria; la antología de la demo es ficticia.",ok:"Grafo actualizado.",err:"JSON o poemas no válidos.",degree:"grado ponderado",centrality:"centralidad",cluster:"clúster",neighbors:"vecinos",themes:"temas",images:"imágenes",hops:"saltos",nopath:"Ningún camino conecta estos poemas."}};
let lang=localStorage.getItem("ara1338-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=null;
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function positions(){const n=data.nodes.length,pos={};
 data.nodes.forEach((node,i)=>{const a=-Math.PI/2+2*Math.PI*i/Math.max(n,1);
  pos[node.title]=[320+215*Math.cos(a),240+175*Math.sin(a)];});return pos;}
function render(){const d=data,t=I18N[lang],pos=positions();
 if(!sel||!pos[sel])sel=d.nodes[0].title;
 const hot=new Set([sel]);d.edges.forEach(e=>{if(e.from===sel)hot.add(e.to);if(e.to===sel)hot.add(e.from);});
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-edges").textContent=d.edge_count;
 document.getElementById("k-clusters").textContent=d.clusters.length;
 document.getElementById("k-bridge").textContent=d.curiosities.bridge_poem.title;
 let svg=d.edges.map(e=>{const a=pos[e.from],b=pos[e.to];
  const cls=(e.from===sel||e.to===sel)?"edge hot":"edge dim";
  return '<line class="'+cls+'" x1="'+a[0]+'" y1="'+a[1]+'" x2="'+b[0]+'" y2="'+b[1]+'" stroke-width="'+(1+e.weight)+'"/>';}).join("");
 svg+=d.nodes.map(n=>{const p=pos[n.title],r=11+n.weighted_degree;
  const anchor=p[0]>=320?"start":"end",dx=p[0]>=320?r+7:-r-7;
  return '<g class="node'+(n.title===sel?" sel":hot.has(n.title)?"":" dim")+'" data-t="'+n.title+'"><circle cx="'+p[0]+'" cy="'+p[1]+'" r="'+r+'"/><text x="'+(p[0]+dx)+'" y="'+(p[1]+4)+'" text-anchor="'+anchor+'">'+n.title+'</text></g>';}).join("");
 document.getElementById("svg").innerHTML=svg;
 const c=d.curiosities;
 document.getElementById("curios").innerHTML=
  '<div class="curio"><span>'+t.toptheme+'</span><strong>'+(c.top_theme?c.top_theme.theme+" ("+c.top_theme.poems+")":"–")+'</strong></div>'+
  '<div class="curio"><span>'+t.farthest+'</span><strong>'+(c.farthest_pair?c.farthest_pair.from+" <> "+c.farthest_pair.to+" ("+c.farthest_pair.hops+" "+t.hops+")":"–")+'</strong></div>'+
  '<div class="curio"><span>'+t.strongest+'</span><strong>'+(c.strongest_pair?c.strongest_pair.from+" <> "+c.strongest_pair.to+" ("+c.strongest_pair.weight+")":"–")+'</strong></div>';
 document.getElementById("cards").innerHTML=d.nodes.map(n=>'<div class="ficha'+(n.title===sel?" sel":"")+'" data-t="'+n.title+'"><strong>'+n.title+'</strong> <small>'+n.author+'</small><br><span class="verse">'+(n.verse||"")+'</span><br><small>'+t.degree+" "+n.weighted_degree+" · "+t.centrality+" "+n.centrality+" · "+t.cluster+" "+n.cluster+"<br>"+t.themes+": "+n.themes.join(", ")+" · "+t.images+": "+n.images.join(", ")+"<br>"+t.neighbors+": "+n.neighbors.map(x=>x.title+" ("+x.weight+")").join(", ")+'</small></div>').join("");
 const titles=d.nodes.map(n=>n.title).sort();
 for(const id of ["fromsel","tosel"]){const el=document.getElementById(id),cur=el.value;
  el.innerHTML=titles.map(x=>'<option>'+x+'</option>').join("");
  if(titles.includes(cur))el.value=cur;}
 if(document.getElementById("fromsel").value===document.getElementById("tosel").value&&titles.length>1)
  document.getElementById("tosel").value=titles[titles.length-1];
 document.querySelectorAll("[data-t]").forEach(e=>e.onclick=()=>{sel=e.dataset.t;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1338-lang",lang);apply();});
document.getElementById("find").onclick=()=>{const a=document.getElementById("fromsel").value,b=document.getElementById("tosel").value;
 const adj={};data.edges.forEach(e=>{(adj[e.from]=adj[e.from]||[]).push(e.to);(adj[e.to]=adj[e.to]||[]).push(e.from);});
 const prev={[a]:null},q=[a];
 while(q.length){const v=q.shift();if(v===b)break;(adj[v]||[]).slice().sort().forEach(w=>{if(!(w in prev)){prev[w]=v;q.push(w);}});}
 const out=document.getElementById("pathout");
 if(!(b in prev)){out.textContent=I18N[lang].nopath;return;}
 const path=[];let v=b;while(v!==null){path.push(v);v=prev[v];}path.reverse();
 out.textContent=path.join(" → ")+" ("+(path.length-1)+" "+I18N[lang].hops+")";};
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/explore",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=null; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({poems:[{title:"Tide of Paper",author:"L. Maré",themes:["sea","memory"],images:["moon","boat"]},{title:"Moon over the Harbor",author:"R. Farol",themes:["sea","night"],images:["moon","lighthouse"]}]},null,2);
apply();
</script></body></html>
"""
