# -*- coding: utf-8 -*-
"""Shared CSS + Chart.js helper JS for the Belmont deliverables."""

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
:root{
 --navy:#1a3a6b; --navy-mid:#24508a; --teal:#2b7a9e; --teal-light:#dbeeff;
 --gold:#c8992a; --gold-light:#fef3dc; --crimson:#a63228; --crimson-light:#fde8e6;
 --purple:#6b4fa8; --purple-light:#ede9fe; --green:#2d7a4f; --green-light:#d4f0e1;
 --slate:#64748b; --ink:#1e293b; --bg:#f5f8fc; --card:#ffffff; --border:#dde5ef;
 --sans:'Inter',-apple-system,sans-serif; --serif:'Playfair Display',Georgia,serif;
}
html{scroll-behavior:smooth}
body{font-family:var(--sans);background:var(--bg);color:var(--ink);line-height:1.55;
 -webkit-font-smoothing:antialiased;font-size:15px}
h1,h2,h3,h4{font-family:var(--serif)}
a{color:var(--teal)}
::selection{background:var(--teal-light)}
canvas{max-width:100%}
.fade-in{opacity:0;transform:translateY(10px)}
.fade-in.in{animation:fadeIn .5s ease forwards}
@keyframes fadeIn{to{opacity:1;transform:none}}
.wrap{max-width:1280px;margin:0 auto;padding:0 24px}

/* ---- header ---- */
header.hero{position:relative;overflow:hidden;color:#fff;
 background:linear-gradient(135deg,var(--navy) 0%,var(--navy-mid) 62%,#2b69a8 100%);
 box-shadow:0 4px 22px rgba(26,58,107,.28)}
header.hero::before{content:"";position:absolute;inset:-40% -10% auto auto;width:60%;height:200%;
 background:linear-gradient(14deg,rgba(43,122,158,.34),rgba(200,153,42,.20));transform:rotate(14deg);pointer-events:none}
.hero-inner{position:relative;z-index:1;padding:30px 24px 34px;max-width:1280px;margin:0 auto;
 display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap}
.eyebrow{color:var(--gold);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase}
header.hero h1{font-size:clamp(32px,5vw,54px);font-weight:800;line-height:1.03;margin:10px 0 8px;max-width:760px}
header.hero p.sub{color:#cfe0f4;max-width:680px;font-size:15.5px}
.attrib{background:rgba(255,255,255,.1);backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,.22);
 border-radius:14px;padding:15px 18px;min-width:230px;max-width:300px}
.attrib .seal{display:flex;align-items:center;gap:11px}
.attrib .badge-circle{width:46px;height:46px;border-radius:50%;border:2px solid var(--gold);
 display:flex;align-items:center;justify-content:center;font-family:var(--serif);font-weight:800;
 font-size:18px;color:var(--gold);flex:0 0 auto}
.attrib .t1{font-weight:800;font-size:13px;color:#fff;line-height:1.15}
.attrib .t2{font-size:11px;color:#bcd0ec;margin-top:8px;line-height:1.4}

/* ---- stat band ---- */
.statband{background:var(--navy);border-bottom:3px solid var(--gold)}
.statband .grid{max-width:1280px;margin:0 auto;display:grid;grid-template-columns:repeat(4,1fr)}
.stat{padding:22px 26px;color:#fff;position:relative}
.stat+.stat::before{content:"";position:absolute;left:0;top:24%;height:52%;width:1px;background:rgba(255,255,255,.16)}
.stat .n{font-family:var(--serif);font-size:30px;font-weight:800;color:var(--gold);line-height:1}
.stat .l{font-size:12.5px;color:#c7d3ea;margin-top:7px}

/* ---- kpi ---- */
.kpis{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin-top:26px}
.kpi{position:relative;background:var(--card);border-radius:18px;padding:20px 20px 20px 26px;overflow:hidden;
 box-shadow:0 3px 14px rgba(26,58,107,.06);transition:transform .2s ease,box-shadow .2s ease}
.kpi:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(26,58,107,.13)}
.kpi .bar{position:absolute;left:0;top:0;bottom:0;width:6px}
.kpi .l{font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--slate);margin-bottom:7px}
.kpi .n{font-family:var(--serif);font-size:30px;font-weight:800;color:var(--navy);line-height:1.05}
.kpi .n.sm{font-size:21px;line-height:1.15}
.kpi .s{font-size:12px;color:var(--slate);margin-top:6px}
.kpi.navy .bar{background:var(--navy)} .kpi.teal .bar{background:var(--teal)}
.kpi.crim .bar{background:var(--crimson)} .kpi.gold .bar{background:var(--gold)} .kpi.purple .bar{background:var(--purple)}
.kpi.teal .n{color:var(--teal)} .kpi.crim .n{color:var(--crimson)} .kpi.gold .n{color:#a16207} .kpi.purple .n{color:var(--purple)}

/* ---- section labels ---- */
.seclabel{margin:42px 0 18px;padding-left:16px;border-left:6px solid var(--gold)}
.seclabel.teal{border-color:var(--teal)} .seclabel.crim{border-color:var(--crimson)}
.seclabel.purple{border-color:var(--purple)} .seclabel.green{border-color:var(--green)}
.seclabel.navy{border-color:var(--navy)} .seclabel.gold{border-color:var(--gold)}
.seclabel .t{font-family:var(--serif);font-size:13px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--slate)}
.seclabel h2{font-size:26px;color:var(--navy);font-weight:800;margin-top:2px}
.seclabel p{font-size:13.5px;color:var(--slate)}

/* ---- grid + cards ---- */
.cardgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.card{background:var(--card);border-radius:18px;padding:20px;box-shadow:0 3px 14px rgba(26,58,107,.06);
 transition:transform .2s ease,box-shadow .2s ease;display:flex;flex-direction:column}
.card:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(26,58,107,.13)}
.card.span2{grid-column:span 2}
.card-head{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;margin-bottom:4px}
.card-head h3{font-size:18px;color:var(--navy);line-height:1.18}
.card-q{font-size:12.5px;color:var(--slate);margin:3px 0 12px;font-style:italic}
.chart-box{position:relative;flex:1;min-height:220px}
.card-foot{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:12px;
 padding-top:11px;border-top:1px solid var(--border);flex-wrap:wrap}
.card-foot .hint{font-size:12px;color:var(--slate)}
.footnote{font-size:11.5px;color:var(--slate);font-style:italic;margin-top:9px;line-height:1.45}
.badge{display:inline-flex;align-items:center;gap:5px;font-size:11px;font-weight:700;
 padding:3px 9px;border-radius:8px;letter-spacing:.02em}
.badge.survey{background:var(--teal-light);color:#0f6e90}
.badge.acs{background:var(--gold-light);color:#92610e}
.badge.donahue{background:var(--purple-light);color:#5b3fa0}
.badge.n{background:#eef2f9;color:var(--navy)}

/* ---- insight callouts ---- */
.insight{margin-top:16px;border-radius:14px;padding:14px 18px;font-size:13.8px;line-height:1.5}
.insight.warn{background:var(--crimson-light);border:1px solid #f3c0bb;color:#7c1d15}
.insight.gold{background:var(--gold-light);border:1px solid #f0d79a;color:#7a560f}
.insight.teal{background:var(--teal-light);border:1px solid #b6dcf2;color:#10597a}
.insight.green{background:var(--green-light);border:1px solid #a9dcc0;color:#1c5738}
.insight.purple{background:var(--purple-light);border:1px solid #cfc2ef;color:#4c357f}
.insight b{font-weight:800}
.redbadge{display:inline-flex;align-items:center;gap:6px;background:var(--crimson);color:#fff;font-size:12px;
 font-weight:700;padding:6px 12px;border-radius:8px;margin-top:10px;align-self:flex-start}

/* ---- big stat block ---- */
.bigstat{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;
 flex:1;padding:18px 8px}
.bigstat .big{font-family:var(--serif);font-weight:800;font-size:74px;line-height:1;color:var(--crimson)}
.bigstat .cap{font-size:14px;color:var(--ink);max-width:300px;margin-top:8px;font-weight:600}
.bigstat .sub{font-size:12.5px;color:var(--slate);margin-top:10px}

/* ---- treemap ---- */
.treemap{position:relative;width:100%;height:380px;border-radius:12px;overflow:hidden;background:#eef2f8}
.tm-tile{position:absolute;overflow:hidden;border:2px solid #fff;border-radius:5px;color:#fff;
 transition:filter .2s ease;cursor:default}
.tm-tile:hover{filter:brightness(1.08)}
.tm-in{padding:8px 9px}
.tm-lbl{display:block;font-weight:700;line-height:1.12;text-shadow:0 1px 2px rgba(0,0,0,.28)}
.tm-pct{display:block;font-family:var(--serif);font-weight:800;opacity:.95;margin-top:2px}
.tm-legend{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:12px;font-size:11.5px;color:var(--slate)}
.tm-legend span{display:inline-flex;align-items:center;gap:6px}
.tm-legend i{width:11px;height:11px;border-radius:3px;display:inline-block}

/* ---- word cloud ---- */
.wordcloud{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:6px 16px;
 padding:18px 10px;min-height:260px;align-content:center;flex:1}
.wc-word{font-family:var(--serif);font-weight:700;line-height:1.05;cursor:default;transition:transform .2s ease}
.wc-word:hover{transform:scale(1.12)}
.wc-word small{font-family:var(--sans);font-weight:700;font-size:.5em;opacity:.7;vertical-align:super}

/* ---- carousel ---- */
.carousel{position:relative;border-radius:16px;padding:26px 52px;margin-top:8px;min-height:160px;overflow:hidden;
 background:#eef4fb}
.carousel::before{content:"\201C";position:absolute;left:16px;top:2px;font-family:var(--serif);
 font-size:84px;color:var(--teal);line-height:1;opacity:.55}
.qc-slide{display:none}
.qc-slide.active{display:block;animation:fadeIn .4s ease}
.qc-slide p{font-family:var(--serif);font-style:italic;font-size:1.08rem;color:var(--navy);line-height:1.5}
.qc-slide cite{display:block;font-style:normal;font-family:var(--sans);font-size:12px;font-weight:700;
 color:var(--teal);margin-top:10px;letter-spacing:.02em}
.qc-nav{position:absolute;top:50%;transform:translateY(-50%);width:34px;height:34px;border-radius:50%;border:none;
 background:#fff;color:var(--navy);font-size:17px;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.12);transition:.2s ease}
.qc-nav:hover{background:var(--navy);color:#fff}
.qc-prev{left:10px} .qc-next{right:10px}
.qc-foot{display:flex;align-items:center;justify-content:space-between;margin-top:14px}
.qc-dots{display:flex;gap:6px;flex-wrap:wrap}
.qc-dot{width:8px;height:8px;border-radius:50%;border:none;background:rgba(26,58,107,.22);cursor:pointer;padding:0}
.qc-dot.active{background:var(--teal);transform:scale(1.25)}
.qc-counter{font-size:12px;color:var(--slate);font-weight:600}

/* ---- recommendation cards ---- */
.recgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}
.rec{background:var(--card);border-radius:18px;padding:22px 22px 22px 24px;border-left:6px solid var(--navy);
 box-shadow:0 3px 14px rgba(26,58,107,.06);transition:transform .2s ease,box-shadow .2s ease}
.rec:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(26,58,107,.13)}
.rec-head{display:flex;align-items:center;gap:12px;margin-bottom:8px}
.rec-head .ico{font-size:26px;line-height:1}
.rec-head h3{font-size:18px;color:var(--navy);flex:1;line-height:1.15}
.prio{font-size:10.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;padding:4px 9px;border-radius:7px;white-space:nowrap}
.prio.Critical{background:var(--crimson-light);color:#7c1d15}
.prio.High{background:var(--gold-light);color:#7a560f}
.prio.Important{background:var(--teal-light);color:#10597a}
.rec p.sum{font-size:13.3px;color:#3a4757;line-height:1.55}
.evbars{margin:14px 0 4px;display:flex;flex-direction:column;gap:9px}
.evbar .ev-top{display:flex;justify-content:space-between;font-size:11.5px;color:var(--slate);margin-bottom:3px}
.evbar .ev-top b{color:var(--navy);font-family:var(--serif);font-weight:800}
.ev-track{height:8px;background:#eef2f9;border-radius:6px;overflow:hidden}
.ev-fill{height:100%;border-radius:6px;background:linear-gradient(90deg,var(--teal),var(--navy))}
.rec.crit .ev-fill{background:linear-gradient(90deg,#d98379,var(--crimson))}
.rec-actions{margin:12px 0 0;padding-left:0;list-style:none;display:flex;flex-direction:column;gap:6px}
.rec-actions li{font-size:12.6px;color:#3a4757;padding-left:24px;position:relative;line-height:1.45}
.rec-actions li::before{content:"➜";position:absolute;left:0;top:0;color:var(--teal);font-weight:700}
.rec-quote{margin-top:14px;font-family:var(--serif);font-style:italic;font-size:13px;color:var(--navy);
 background:#f3f7fc;border-radius:11px;padding:12px 14px;line-height:1.45}
.rec-tags{margin-top:12px;display:flex;flex-wrap:wrap;gap:6px}
.rec-tags span{font-size:10.5px;font-weight:700;color:var(--slate);background:#eef2f9;border-radius:6px;padding:3px 8px}

/* ---- footer ---- */
footer{background:var(--navy);color:#c7d3ea;margin-top:52px;padding:36px 24px}
footer .fwrap{max-width:1280px;margin:0 auto}
footer h4{color:#fff;font-size:19px}
footer .meta{font-size:13px;color:var(--gold);margin:5px 0 14px;font-weight:600}
footer .note{font-size:12.5px;max-width:900px;line-height:1.6;color:#9fb3d4}

/* ---- color-coded card top borders (by dashboard section) ---- */
.cardgrid.s-crim>.card{border-top:3px solid var(--crimson)}
.cardgrid.s-teal>.card{border-top:3px solid var(--teal)}
.cardgrid.s-purple>.card{border-top:3px solid var(--purple)}
.cardgrid.s-green>.card{border-top:3px solid var(--green)}
.cardgrid.s-navy>.card{border-top:3px solid var(--navy)}
.cardgrid.s-gold>.card{border-top:3px solid var(--gold)}

/* ---- KPI data-integrity footnote ---- */
.kpi .kpi-foot{font-size:9.5px;color:var(--slate);font-style:italic;margin-top:9px;line-height:1.35;opacity:.85}

/* ---- 5-up stat band + emphasised number + warning stat ---- */
.statband .grid.g5{grid-template-columns:repeat(5,1fr)}
.stat .n em{font-style:normal;color:var(--gold)}
.stat.warn{background:var(--crimson)}
.stat.warn .n em{color:#fff}
.stat.warn .l{color:#f6d6d2}
.stat.warn+.stat::before,.stat.warn::before{background:rgba(255,255,255,.28)}

/* ---- print / export button (header) ---- */
.printbtn{position:absolute;top:18px;right:24px;z-index:3;background:transparent;
 border:1.5px solid rgba(255,255,255,.6);color:#fff;font-family:var(--sans);font-size:12.5px;font-weight:600;
 padding:7px 13px;border-radius:9px;cursor:pointer;transition:.18s ease;letter-spacing:.02em}
.printbtn:hover{background:rgba(255,255,255,.16);border-color:#fff}

/* ---- quote carousel heading wrapper ---- */
.carousel-wrap{margin:18px 0 4px}
.carousel-title{font-family:var(--serif);font-size:21px;color:var(--navy);font-weight:800;margin-bottom:10px}

/* ---- accessible high-contrast mode ---- */
.hc { --navy: #000080; --teal: #006600; --gold: #8B6914; --crimson: #8B0000; --purple: #4B0082; --green: #004d00; --bg: #ffffff; --card: #f8f8f8; --ink: #000000; --slate: #333333; --border: #000000; }
.hc .card, .hc .rec, .hc .kpi { border: 2px solid #000; }
.hc .insight { border-width: 2px; }
.aa-btn { position: fixed; bottom: 74px; right: 24px; z-index: 999; background: var(--navy); color: #fff; border: 2px solid #fff; border-radius: 8px; font-size: 13px; font-weight: 800; padding: 8px 11px; cursor: pointer; font-family: var(--sans); letter-spacing: .04em; box-shadow: 0 4px 14px rgba(0,0,0,.22); transition: .2s ease; }
.aa-btn:hover { background: #fff; color: var(--navy); }
.gen-line { margin-top: 14px; font-size: 10.5px; color: #8da3c6; letter-spacing: .03em; }

@media(max-width:980px){
 .kpis{grid-template-columns:repeat(2,1fr)} .statband .grid{grid-template-columns:repeat(2,1fr)}
 .statband .grid.g5{grid-template-columns:repeat(2,1fr)}
 .stat+.stat::before{display:none}
}
@media(max-width:768px){
 .cardgrid,.recgrid{grid-template-columns:1fr} .card.span2{grid-column:span 1}
 .kpis{grid-template-columns:1fr} .statband .grid{grid-template-columns:1fr}
 .statband .grid.g5{grid-template-columns:1fr}
 .age-compare-grid{grid-template-columns:1fr}
 .timeline{grid-template-columns:1fr !important}
 .heatmap-bar{flex-direction:column;height:auto}
 .hm-seg{height:48px}
}
@media print{.printbtn,.aa-btn,#actionToggle,#btt{display:none}}
"""

# ---------------------------------------------------------------------------
# Chart.js helper library (runs after the inlined Chart.js v4.4.1 source)
# ---------------------------------------------------------------------------
HELPERS_JS = r"""
const chartRegistry={};
function destroyChart(id){if(chartRegistry[id]){try{chartRegistry[id].destroy();}catch(e){}delete chartRegistry[id];}}
function trunc(s,n){s=String(s);return s.length>n?s.slice(0,n-1)+'…':s;}
Chart.defaults.font.family="Inter, system-ui, sans-serif";
Chart.defaults.font.size=12;
Chart.defaults.color="#475569";
const ANIM={duration:800,easing:'easeOutQuart'};
const PALETTE=['#2b7a9e','#1a3a6b','#c8992a','#a63228','#6b4fa8','#2d7a4f','#0369a1','#c2410c','#065f46','#be185d','#92400e','#1d4ed8','#15803d','#b45309','#0891b2'];
const AGECOL={'Age 60–69':'#2b7a9e','Age 70–79':'#1a3a6b','Age 80+':'#c8992a','All Ages':'#6b4fa8'};
const CATCOL={fitness:'#2b7a9e',education:'#1a3a6b',social:'#c8992a',wellness:'#6b4fa8',arts:'#2d7a4f'};
function css(v){return getComputedStyle(document.documentElement).getPropertyValue(v).trim()||v;}
function resolve(c){return (c&&c.indexOf('var(')===0)?css(c.slice(4,-1)):c;}

/* Enhancement 2: rich interpretive tooltip — %, dataset label, AND the estimated
   raw count of respondents (val/100 × 1,944). The value axis is resolved from the
   chart's orientation (indexAxis) so vertical and horizontal bars both read correctly. */
function pctTip(opts){opts=opts||{};
 function valOf(item){var p=item.parsed;
  if(p!==null&&typeof p==='object'){return item.chart.options.indexAxis==='y'?p.x:p.y;}
  return p;}
 return{
  backgroundColor:'#0f2044',padding:13,cornerRadius:11,
  titleFont:{family:"'Playfair Display', serif",size:15,weight:'800'},
  bodyFont:{family:"'Inter', sans-serif",size:12},
  titleColor:'#f0d79a',bodyColor:'#cfe0f4',
  borderColor:'rgba(200,153,42,.4)',borderWidth:1,
  displayColors:true,boxWidth:10,boxHeight:10,
  callbacks:{
   title:function(items){return items[0]?items[0].label:'';},
   label:function(item){var val=valOf(item);
    var pct=typeof val==='number'?val.toFixed(1)+'%':val;
    var ds=item.dataset.label||'';
    return ' '+(ds?ds+': ':'')+pct+' of respondents';},
   afterLabel:function(item){var val=valOf(item);
    if(typeof val!=='number')return '';
    var n=Math.round(val/100*1944);
    return ' ≈ '+n.toLocaleString()+' of 1,944 respondents';}
  }
 };}

/* single-series horizontal bar with inline % labels */
const lblPlugin={id:'lbl',afterDatasetsDraw(ch){if(!ch.config.options.plugins.lbl)return;
 const meta=ch.getDatasetMeta(0),ctx=ch.ctx,horiz=ch.options.indexAxis==='y';
 ctx.save();ctx.font='600 11px Inter, sans-serif';ctx.fillStyle='#475569';
 ctx.textBaseline='middle';ctx.textAlign=horiz?'left':'center';
 meta.data.forEach((b,i)=>{const v=ch.data.datasets[0].data[i];
   if(horiz)ctx.fillText(v+'%',b.x+7,b.y);else ctx.fillText(v+'%',b.x,b.y-7);});ctx.restore();}};
Chart.register(lblPlugin);

function hbar(id,items,o){o=o||{};destroyChart(id);
 const cols=items.map((d,i)=>resolve(d.color)||(o.color?resolve(o.color):PALETTE[i%PALETTE.length]));
 const ch=new Chart(document.getElementById(id),{
  type:'bar',
  data:{labels:items.map(d=>d.label),datasets:[{data:items.map(d=>d.value),backgroundColor:cols,borderRadius:6,borderSkipped:false,maxBarThickness:30}]},
  options:{
   indexAxis:'y',responsive:true,maintainAspectRatio:false,animation:ANIM,layout:{padding:{right:38}},
   plugins:{legend:{display:false},tooltip:pctTip(),lbl:true},
   scales:{
    x:{beginAtZero:true,max:o.max,grid:{color:'#eef2f7'},ticks:{callback:v=>v+'%'}},
    y:{grid:{display:false},ticks:{font:{size:11.5},autoSkip:false,callback:function(v){return trunc(this.getLabelForValue(v),o.labelLen||32);}}}
   }
  }
 });
 chartRegistry[id]=ch;return ch;}

function vbar(id,items,o){o=o||{};destroyChart(id);
 const cols=items.map((d,i)=>resolve(d.color)||(o.color?resolve(o.color):PALETTE[i%PALETTE.length]));
 const ch=new Chart(document.getElementById(id),{
  type:'bar',
  data:{labels:items.map(d=>d.label),datasets:[{data:items.map(d=>d.value),backgroundColor:cols,borderRadius:7,borderSkipped:false,maxBarThickness:64}]},
  options:{
   responsive:true,maintainAspectRatio:false,animation:ANIM,layout:{padding:{top:20}},
   plugins:{legend:{display:false},tooltip:pctTip(),lbl:true},
   scales:{
    y:{beginAtZero:true,max:o.maxY||o.max,grid:{color:'#eef2f7'},ticks:{callback:v=>v+'%'}},
    x:{grid:{display:false},ticks:{font:{size:11.5}}}
   }
  }
 });
 chartRegistry[id]=ch;return ch;}

/* vertical bar for raw counts (no % suffix) — mirrors vbar; per-item color supported */
function vbarN(id,items,o){o=o||{};destroyChart(id);
 const cols=items.map((d,i)=>resolve(d.color)||(o.color?resolve(o.color):PALETTE[i%PALETTE.length]));
 const fmt=v=>Number(v).toLocaleString();
 const lblN={id:'lblN'+id,afterDatasetsDraw(ch){const meta=ch.getDatasetMeta(0),ctx=ch.ctx;
   ctx.save();ctx.font="800 13px 'Playfair Display', serif";ctx.fillStyle='#1a3a6b';
   ctx.textBaseline='bottom';ctx.textAlign='center';
   meta.data.forEach((b,i)=>ctx.fillText(fmt(ch.data.datasets[0].data[i]),b.x,b.y-6));ctx.restore();}};
 const ch=new Chart(document.getElementById(id),{
  type:'bar',
  data:{labels:items.map(d=>d.label),datasets:[{data:items.map(d=>d.value),backgroundColor:cols,borderRadius:7,borderSkipped:false,maxBarThickness:64}]},
  options:{
   responsive:true,maintainAspectRatio:false,animation:ANIM,layout:{padding:{top:26}},
   plugins:{legend:{display:false},tooltip:{backgroundColor:'#1a3a6b',padding:11,cornerRadius:9,
     callbacks:{label:(c)=>'  '+fmt(c.parsed.y)}}},
   scales:{
    y:{beginAtZero:true,max:o.maxY||o.max,grid:{color:'#eef2f7'},ticks:{callback:v=>Number(v).toLocaleString()}},
    x:{grid:{display:false},ticks:{font:{size:11.5}}}
   }
  },
  plugins:[lblN]
 });
 chartRegistry[id]=ch;return ch;}

/* multi-series grouped or stacked bar (horizontal default) */
function multiBar(id,labels,series,o){o=o||{};destroyChart(id);
 const horiz=o.horizontal!==false;
 const ds=series.map((s,i)=>({label:s.label,data:s.data,backgroundColor:resolve(s.color)||PALETTE[i%PALETTE.length],borderRadius:o.stacked?0:5,borderSkipped:false,maxBarThickness:o.thick||(o.stacked?52:26),borderColor:'#fff',borderWidth:o.stacked?1:0}));
 const xTicks=horiz?{callback:v=>v+'%'}:{font:{size:11.5},autoSkip:false,callback:function(v){return trunc(this.getLabelForValue(v),o.labelLen||16);}};
 const yTicks=horiz?{font:{size:11.5},autoSkip:false,callback:function(v){return trunc(this.getLabelForValue(v),o.labelLen||30);}}:{callback:v=>v+'%'};
 const ch=new Chart(document.getElementById(id),{
  type:'bar',
  data:{labels:labels,datasets:ds},
  options:{
   indexAxis:horiz?'y':'x',responsive:true,maintainAspectRatio:false,animation:ANIM,
   plugins:{legend:{position:'bottom',labels:{boxWidth:12,boxHeight:12,padding:11,font:{size:11.5}}},tooltip:pctTip()},
   scales:{
    x:{stacked:!!o.stacked,beginAtZero:true,max:(horiz&&o.stacked)?100:o.max,grid:{color:'#eef2f7'},ticks:xTicks},
    y:{stacked:!!o.stacked,beginAtZero:true,max:(!horiz&&o.stacked)?100:o.maxY,grid:horiz?{display:false}:{color:'#eef2f7'},ticks:yTicks}
   }
  }
 });
 chartRegistry[id]=ch;return ch;}

function donut(id,items,o){o=o||{};destroyChart(id);
 const cols=items.map((d,i)=>resolve(d.color)||PALETTE[i%PALETTE.length]);
 const plugins=[];
 if(o.centerText){plugins.push({id:'ct'+id,afterDraw(c){const ctx=c.ctx,
   x=(c.chartArea.left+c.chartArea.right)/2,y=(c.chartArea.top+c.chartArea.bottom)/2;
   ctx.save();ctx.textAlign='center';ctx.fillStyle=resolve(o.centerColor||'var(--navy)');
   ctx.font="800 30px 'Playfair Display', serif";ctx.fillText(o.centerText,x,y-6);
   ctx.font='600 11px Inter, sans-serif';ctx.fillStyle='#64748b';
   ctx.fillText(o.centerSub||'',x,y+15);ctx.restore();}});}
 const ch=new Chart(document.getElementById(id),{type:'doughnut',
  data:{labels:items.map(d=>d.label),datasets:[{data:items.map(d=>d.value),backgroundColor:cols,
   borderColor:'#fff',borderWidth:2,hoverOffset:8}]},
  options:{responsive:true,maintainAspectRatio:false,animation:ANIM,cutout:o.cutout||'62%',
   plugins:{legend:{position:o.legend||'bottom',labels:{boxWidth:12,boxHeight:12,padding:9,font:{size:11.5},
     generateLabels:(c)=>c.data.labels.map((l,i)=>({text:trunc(l,30)+'  '+items[i].value+'%',
      fillStyle:cols[i],strokeStyle:cols[i],index:i}))}},
    tooltip:{backgroundColor:'#1a3a6b',padding:11,cornerRadius:9,
     callbacks:{label:(c)=>'  '+c.label+': '+c.parsed+'%'}}}},
  plugins:plugins});
 chartRegistry[id]=ch;return ch;}

function lollipop(id,items,o){o=o||{};destroyChart(id);const color=resolve(o.color||'var(--teal)');
 const dot={id:'dot'+id,afterDatasetsDraw(ch){const meta=ch.getDatasetMeta(0),ctx=ch.ctx;
   meta.data.forEach((b,i)=>{ctx.save();ctx.fillStyle=color;ctx.beginPath();ctx.arc(b.x,b.y,6.5,0,Math.PI*2);
     ctx.fill();ctx.lineWidth=2;ctx.strokeStyle='#fff';ctx.stroke();ctx.restore();});
   ctx.save();ctx.font='600 11px Inter, sans-serif';ctx.fillStyle='#475569';ctx.textBaseline='middle';
   meta.data.forEach((b,i)=>ctx.fillText(items[i].value+'%',b.x+12,b.y));ctx.restore();}};
 const ch=new Chart(document.getElementById(id),{
  type:'bar',
  data:{labels:items.map(d=>d.label),datasets:[{data:items.map(d=>d.value),backgroundColor:color,barThickness:3,borderSkipped:false}]},
  options:{
   indexAxis:'y',responsive:true,maintainAspectRatio:false,animation:ANIM,layout:{padding:{right:42}},
   plugins:{legend:{display:false},tooltip:pctTip()},
   scales:{
    x:{beginAtZero:true,grid:{color:'#eef2f7'},ticks:{callback:v=>v+'%'}},
    y:{grid:{display:false},ticks:{font:{size:11.5},autoSkip:false,callback:function(v){return trunc(this.getLabelForValue(v),o.labelLen||34);}}}
   }
  },
  plugins:[dot]
 });
 chartRegistry[id]=ch;return ch;}

/* ---- squarified treemap (HTML/CSS) ---- */
function squarify(items,x,y,w,h){const total=items.reduce((s,d)=>s+d.value,0)||1;
 let nodes=items.map(d=>({d:d,area:d.value/total*w*h}));const out=[];let X=x,Y=y,W=w,H=h,i=0;
 function worst(row,side){let sum=0,mn=Infinity,mx=0;for(const r of row){sum+=r.area;if(r.area<mn)mn=r.area;if(r.area>mx)mx=r.area;}
  const s2=sum*sum,sd2=side*side;return Math.max(sd2*mx/s2,s2/(sd2*mn));}
 while(i<nodes.length){const side=Math.min(W,H);if(side<=0)break;let row=[],best=Infinity;
  while(i<nodes.length){const test=row.concat([nodes[i]]),wv=worst(test,side);
   if(row.length===0||wv<=best){best=wv;row.push(nodes[i]);i++;}else break;}
  const sum=row.reduce((s,r)=>s+r.area,0),thick=sum/side;
  if(W>=H){let cy=Y;for(const r of row){const rh=r.area/thick;out.push({d:r.d,x:X,y:cy,w:thick,h:rh});cy+=rh;}X+=thick;W-=thick;}
  else{let cx=X;for(const r of row){const rw=r.area/thick;out.push({d:r.d,x:cx,y:Y,w:rw,h:thick});cx+=rw;}Y+=thick;H-=thick;}}
 return out;}
function treemap(el,items){const W=el.clientWidth||600,H=el.clientHeight||380;
 const tiles=squarify(items,0,0,W,H);el.innerHTML='';
 tiles.forEach(t=>{const d=t.d,div=document.createElement('div');div.className='tm-tile';
  div.style.left=t.x+'px';div.style.top=t.y+'px';div.style.width=Math.max(0,t.w)+'px';div.style.height=Math.max(0,t.h)+'px';
  div.style.background=resolve(CATCOL[d.cat]||PALETTE[0]);
  const fs=Math.max(10,Math.min(18,Math.sqrt(t.w*t.h)/8));div.title=d.label+': '+d.value+'%';
  if(t.w>52&&t.h>32){div.innerHTML='<div class="tm-in" style="font-size:'+fs+'px"><span class="tm-lbl">'+
   (t.h>62?d.label:trunc(d.label,Math.floor(t.w/(fs*0.58))))+'</span><span class="tm-pct">'+d.value+'%</span></div>';}
  el.appendChild(div);});}

function wordcloud(el,items){const mx=Math.max(...items.map(d=>d.value)),mn=Math.min(...items.map(d=>d.value));
 el.innerHTML='';items.forEach((d,i)=>{const t=mx===mn?1:(d.value-mn)/(mx-mn);const fs=15+t*27;
  const sp=document.createElement('span');sp.className='wc-word';sp.style.fontSize=fs.toFixed(1)+'px';
  sp.style.color=PALETTE[i%PALETTE.length];sp.style.opacity=(0.6+t*0.4).toFixed(2);
  sp.innerHTML=d.label+' <small>'+d.value+'%</small>';sp.title=d.label+': '+d.value+'%';el.appendChild(sp);});}

function initCarousel(root){const slides=[].slice.call(root.querySelectorAll('.qc-slide')),
  dots=[].slice.call(root.querySelectorAll('.qc-dot')),counter=root.querySelector('.qc-counter');
 let idx=0,timer=null;if(!slides.length)return;
 function show(n){idx=(n+slides.length)%slides.length;slides.forEach((s,i)=>s.classList.toggle('active',i===idx));
  dots.forEach((d,i)=>d.classList.toggle('active',i===idx));if(counter)counter.textContent=(idx+1)+' of '+slides.length;}
 const pv=root.querySelector('.qc-prev'),nx=root.querySelector('.qc-next');
 if(pv)pv.addEventListener('click',()=>{show(idx-1);reset();});
 if(nx)nx.addEventListener('click',()=>{show(idx+1);reset();});
 dots.forEach((d,i)=>d.addEventListener('click',()=>{show(i);reset();}));
 function start(){timer=setInterval(()=>show(idx+1),8000);}function reset(){clearInterval(timer);start();}
 root.addEventListener('mouseenter',()=>clearInterval(timer));root.addEventListener('mouseleave',start);show(0);start();}

/* staggered fade-in */
function observeFades(){const els=[].slice.call(document.querySelectorAll('.fade-in'));
 const io=new IntersectionObserver((ents)=>{ents.forEach(e=>{if(e.isIntersecting){
   const i=els.indexOf(e.target);setTimeout(()=>e.target.classList.add('in'),Math.min(i,8)*50);
   io.unobserve(e.target);}});},{threshold:.08});
 els.forEach(e=>io.observe(e));}
"""
