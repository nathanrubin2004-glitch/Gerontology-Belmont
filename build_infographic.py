# -*- coding: utf-8 -*-
import os
import belmont_common as C

OUT = os.path.join(C.HERE, "Outputs", "belmont_infographic.html")

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
:root{
 --navy:#1a3a6b;--navy-mid:#24508a;--teal:#2b7a9e;--teal-light:#dbeeff;--gold:#c8992a;--gold-light:#fef3dc;
 --crimson:#a63228;--crimson-light:#fde8e6;--purple:#6b4fa8;--purple-light:#ede9fe;--green:#2d7a4f;--green-light:#d4f0e1;
 --slate:#64748b;--ink:#1e293b;--bg:#f5f8fc;--sans:'Inter',-apple-system,sans-serif;--serif:'Playfair Display',Georgia,serif;
}
body{background:#e9eef5;font-family:var(--sans);color:var(--ink);line-height:1.5;-webkit-font-smoothing:antialiased;padding:24px 0}
.page{width:900px;margin:0 auto;background:#fff;box-shadow:0 8px 40px rgba(26,58,107,.18);overflow:hidden}
h1,h2,h3,.serif{font-family:var(--serif)}
.big-num{font-family:var(--serif);font-weight:800;line-height:1}

/* header */
.ig-head{background:linear-gradient(135deg,var(--navy) 0%,var(--navy-mid) 60%,#2b69a8 100%);color:#fff;
 padding:30px 40px;display:flex;align-items:center;gap:26px;position:relative;overflow:hidden}
.ig-head::after{content:"";position:absolute;inset:-50% -10% auto auto;width:55%;height:240%;
 background:linear-gradient(14deg,rgba(43,122,158,.32),rgba(200,153,42,.20));transform:rotate(14deg)}
.seal{flex:0 0 auto;width:96px;height:96px;border-radius:50%;border:3px solid var(--gold);position:relative;
 display:flex;align-items:center;justify-content:center;text-align:center;z-index:1;
 font-family:var(--serif);background:rgba(255,255,255,.08)}
.seal .b{font-family:var(--serif);font-weight:800;font-size:40px;color:var(--gold);line-height:1;z-index:1}
.seal-ring{position:absolute;inset:0;pointer-events:none}
.seal-ring span{position:absolute;left:calc(50% - 3px);top:3px;width:6px;height:45px;text-align:center;
 font-family:var(--sans);font-size:8px;font-weight:700;color:#d6e3f6;transform-origin:center bottom}
.ig-head .ht{z-index:1;flex:1}
.eyebrow{color:var(--gold);font-size:11px;font-weight:700;letter-spacing:.16em;text-transform:uppercase}
.ig-head h1{font-size:38px;font-weight:800;margin:6px 0 6px;line-height:1.05}
.ig-head .sub{color:#d3e1f5;font-size:14px}
.ig-head .meta{color:var(--gold);font-size:12px;font-weight:700;margin-top:8px;letter-spacing:.02em}
.ig-head .attr{position:absolute;right:34px;bottom:14px;font-size:10px;color:#acc2e4;z-index:1;text-align:right}

/* section scaffold */
.sec{padding:26px 40px;border-top:6px solid #fff}
.sec-h{display:flex;align-items:center;gap:10px;margin-bottom:16px}
.sec-h .tag{font-family:var(--serif);font-weight:800;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:#fff;
 padding:5px 12px;border-radius:8px;background:var(--navy)}
.sec-h .ln{flex:1;height:2px;background:var(--border,#dde5ef);background:#dde5ef}
.sec.teal .tag{background:var(--teal)} .sec.crim .tag{background:var(--crimson)}
.sec.green .tag{background:var(--green)} .sec.purple .tag{background:var(--purple)} .sec.gold .tag{background:var(--gold)}

.cols2{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.cols3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}

/* who we are */
.demo-stat{display:flex;align-items:baseline;gap:12px;padding:10px 0;border-bottom:1px dashed #e2e8f0}
.demo-stat:last-child{border-bottom:none}
.demo-stat .ico{font-size:22px}
.demo-stat .n{font-family:var(--serif);font-weight:800;font-size:26px;color:var(--navy)}
.demo-stat .t{font-size:13px;color:#3a4757}
.popbox{background:#f5f8fc;border-radius:14px;padding:18px 20px}
.popbox h4{font-size:13px;color:var(--navy);margin-bottom:14px;text-transform:uppercase;letter-spacing:.04em}
.popbar{margin-bottom:12px}
.popbar .lab{display:flex;justify-content:space-between;font-size:12px;font-weight:700;color:var(--slate);margin-bottom:4px}
.popbar .lab b{color:var(--navy);font-family:var(--serif)}
.popbar .track{height:18px;background:#e7eef7;border-radius:6px;overflow:hidden}
.popbar .fill{height:100%;border-radius:6px;background:linear-gradient(90deg,var(--teal),var(--navy));
 display:flex;align-items:center;justify-content:flex-end;padding-right:8px;color:#fff;font-size:10.5px;font-weight:700}
.popbar.proj .fill{background:linear-gradient(90deg,var(--gold),#a87c1e)}
.pnote{font-size:10.5px;color:var(--slate);font-style:italic;margin-top:4px}

/* matters most */
.mbox{border-radius:14px;padding:18px;text-align:center;border-top:5px solid var(--gold)}
.mbox.a{background:var(--gold-light);border-color:var(--gold)}
.mbox.b{background:var(--teal-light);border-color:var(--teal)}
.mbox.c{background:var(--crimson-light);border-color:var(--crimson)}
.mbox .ico{font-size:30px}
.mbox .n{font-family:var(--serif);font-weight:800;font-size:38px;color:var(--navy);line-height:1.05;margin:4px 0}
.mbox.c .n{color:var(--crimson)}
.mbox .t{font-size:12.5px;color:#3a4757}

/* financial */
.sec.crim{background:var(--crimson-light)}
.fin-head{font-size:14px;font-weight:700;color:#7c1d15;margin-bottom:14px}
.finbar{display:flex;align-items:center;gap:12px;margin-bottom:9px}
.finbar .lbl{width:160px;font-size:12.5px;font-weight:600;color:var(--ink);text-align:right}
.finbar .track{flex:1;height:22px;background:#fff;border-radius:6px;overflow:hidden}
.finbar .fill{height:100%;background:linear-gradient(90deg,#d07a6f,var(--crimson));border-radius:6px;
 display:flex;align-items:center;justify-content:flex-end;padding-right:9px;color:#fff;font-size:11px;font-weight:800}
.fin-foot{margin-top:14px;background:#fff;border-radius:12px;padding:12px 16px;font-size:13px;color:#7c1d15;font-weight:600;text-align:center}
/* Enhancement 15: financial bar scale reference lines */
.finbar-wrap{position:relative}
.finbar-scale{display:flex;justify-content:space-between;font-size:9.5px;color:var(--slate);margin-bottom:3px;padding-left:168px}
.finbar .track{position:relative}
.finbar .track::after{content:'';position:absolute;top:0;bottom:0;left:25%;width:1px;background:rgba(0,0,0,.1);pointer-events:none}
.finbar .track::before{content:'';position:absolute;top:0;bottom:0;left:50%;width:1px;background:rgba(0,0,0,.15);pointer-events:none}

/* getting around */
.sec.teal{background:var(--teal-light)}
.circ-row{display:flex;justify-content:space-around;gap:10px}
.circ{text-align:center}
.circ .ring{width:120px;height:120px;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;
 margin:0 auto;color:#fff;box-shadow:0 4px 14px rgba(26,58,107,.18)}
.circ .ring .n{font-family:var(--serif);font-weight:800;font-size:34px;line-height:1}
.circ .ring .s{font-size:10px;opacity:.92;margin-top:2px}
.circ .cap{font-size:12px;color:var(--ink);margin-top:8px;font-weight:600;max-width:130px}
.barrier{display:flex;align-items:flex-start;gap:11px;padding:9px 0;border-bottom:1px dashed #b6dcf2}
.barrier:last-child{border:none}
.barrier .ico{font-size:20px}
.barrier .t{font-size:13px;color:#10597a;font-weight:600}
.barrier .t b{color:var(--crimson)}
.note-strong{margin-top:12px;font-size:13px;font-weight:700;color:#10597a;text-align:center}
.walk-why{margin-top:14px;background:#fff;border-radius:10px;padding:11px 13px;font-size:12px;color:#10597a;font-weight:600;line-height:1.5}
.walk-why b{color:var(--navy)}

/* bsc */
.sec.green{background:var(--green-light)}
.bsc3{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:8px}
.bsc-stat{background:#fff;border-radius:14px;padding:16px;text-align:center;border-bottom:4px solid var(--green)}
.bsc-stat .n{font-family:var(--serif);font-weight:800;font-size:36px;color:var(--green);line-height:1}
.bsc-stat .t{font-size:12px;color:#3a4757;margin-top:4px}
.bsc-foot{background:var(--navy);color:#fff;border-radius:12px;padding:12px 16px;text-align:center;font-size:14px;font-weight:600;margin:10px 0 16px}
.bsc-foot b{color:var(--gold)}
.wishlist{display:flex;flex-wrap:wrap;gap:10px}
.wish{flex:1;min-width:150px;background:#fff;border-radius:10px;padding:10px 12px;display:flex;align-items:center;gap:10px;
 border-left:4px solid var(--teal)}
.wish .ico{font-size:20px} .wish .t{font-size:12.5px;font-weight:600;color:var(--ink)}
.wish .t b{font-family:var(--serif);color:var(--navy)}

/* caregiving */
.sec.purple{background:var(--purple-light)}
.cg-left .n{font-family:var(--serif);font-weight:800;font-size:62px;color:var(--purple);line-height:1}
.cg-left .t{font-size:14px;color:#3a4757;font-weight:600;margin-top:4px}
.cg-left .n2{font-family:var(--serif);font-weight:800;font-size:34px;color:var(--navy);margin-top:18px;line-height:1}
.deter{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.dcirc{text-align:center}
.dcirc .ring{border-radius:50%;background:var(--purple);border:4px solid var(--purple);display:flex;flex-direction:column;
 align-items:center;justify-content:center;margin:0 auto;color:#fff;box-shadow:0 4px 14px rgba(107,79,168,.25)}
.dcirc .ring .n{font-family:var(--serif);font-weight:800;line-height:1;color:#fff}
.dcirc .cap{font-size:11.5px;color:#4c357f;margin-top:6px;font-weight:600}

/* priorities */
.sec.gold{background:var(--gold-light)}
.prio-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.prio{background:#fff;border-radius:14px;padding:16px;border-top:5px solid var(--gold)}
.prio.crit{border-top:5px solid var(--crimson)}
.prio.high{border-top:5px solid var(--gold)}
.prio.imp{border-top:5px solid var(--teal)}
.prio-badge{font-size:10px;font-weight:700;display:block;margin-bottom:6px}
.prio .ico{font-size:26px}
.prio h3{font-size:15px;color:var(--navy);margin:6px 0 5px}
.prio p{font-size:12px;color:#3a4757;line-height:1.45}

/* footer */
.ig-foot{background:var(--navy);color:#c7d3ea;padding:22px 40px;text-align:center}
.ig-foot h4{color:#fff;font-size:16px}
.ig-foot p{font-size:11.5px;margin-top:6px;color:#9fb3d4;line-height:1.55}
.ig-foot .gold{color:var(--gold);font-weight:700}

/* ---- accessible high-contrast mode ---- */
.hc { --navy:#000080; --teal:#006600; --gold:#8B6914; --crimson:#8B0000; --purple:#4B0082; --green:#004d00; --ink:#000000; --slate:#333333; }
.hc .mbox,.hc .prio,.hc .bsc-stat,.hc .popbox { border:2px solid #000; }
.aa-btn { position:fixed; bottom:74px; right:24px; z-index:999; background:var(--navy); color:#fff; border:2px solid #fff; border-radius:8px; font-size:13px; font-weight:800; padding:8px 11px; cursor:pointer; font-family:var(--sans); letter-spacing:.04em; box-shadow:0 4px 14px rgba(0,0,0,.22); transition:.2s ease; }
.aa-btn:hover { background:#fff; color:var(--navy); }
.gen-line { margin-top:14px; font-size:10.5px; color:#8da3c6; letter-spacing:.03em; }
/* ---- margin-style annotation callouts ---- */
.margin-note { position:relative; padding-left:18px; margin:12px 0; }
.margin-note::before { content:'→'; position:absolute; left:0; top:0; color:var(--gold); font-weight:800; font-size:14px; }
.margin-note .mn-text { font-size:11.5px; color:var(--navy); font-weight:700; font-style:italic; line-height:1.4; }
.margin-note .mn-stat { font-family:var(--serif); font-size:18px; font-weight:800; color:var(--crimson); display:block; }

@media print{
 body{background:#fff;padding:0}
 .page{box-shadow:none;width:100%}
 .sec{page-break-inside:avoid}
 .aa-btn{display:none}
}
@page{size:auto;margin:8mm}
"""

pop = C.DATA["population"]
maxpop = max(p["value"] for p in pop)
popbars = "".join(
  f'<div class="popbar{" proj" if p["proj"] else ""}"><div class="lab"><span>{p["year"]}{" (projected)" if p["proj"] else ""}</span>'
  f'<b>{p["value"]:,}</b></div><div class="track"><div class="fill" style="width:{round(p["value"]/maxpop*100)}%">'
  f'{p["value"]:,}</div></div></div>'
  for p in pop)

fin = [("Home maintenance", 55), ("Real estate taxes", 35), ("Car repairs", 30),
       ("Utility bills", 22), ("Food", 15)]
finbars = "".join(
  f'<div class="finbar"><div class="lbl">{l}</div><div class="track"><div class="fill" style="width:{v}%">{v}%</div></div></div>'
  for l, v in fin)

deter = [("Social life", 50, 140, 36), ("Mental health", 39, 120, 30),
         ("Physical health", 32, 104, 26), ("Finances", 23, 88, 22)]
deter_html = "".join(
  f'<div class="dcirc"><div class="ring" style="width:{sz}px;height:{sz}px">'
  f'<span class="n" style="font-size:{fs}px">{v}%</span></div>'
  f'<div class="cap">{l}</div></div>'
  for l, v, sz, fs in deter)

priorities = [
  ("🏠", "Housing Stability", "Expand tax relief and home-repair access so residents can afford to stay.", "crit", "🔴 Critical", "37%", "of older homeowners cost-burdened"),
  ("🚶", "Walkable Streets", "Prioritize sidewalk repair and mobility aids for safe, independent travel.", "crit", "🔴 Critical", "52%", "of non-drivers cite unsafe sidewalks"),
  ("📋", "BSC Programming", "Add evening hours, an awareness campaign, and lifelong-learning offerings.", "high", "🟡 High Priority", "69%", "of non-participants unaware of offerings"),
  ("🤝", "Caregiver Support", "Launch a memory café, behavioral-health programming, and a dementia-friendly initiative.", "high", "🟡 High Priority", "41%", "currently or recently caregiving"),
  ("📣", "Civic Inclusion", "Adopt Reframing Aging language, a Senior Civic Academy, and a no-wrong-door policy.", "high", "🟡 High Priority", "50%", "don't know who to contact for services"),
  ("🌐", "Age-Friendly Belmont", "Integrate age-friendly principles across all town departments by 2035.", "imp", "🟢 Important", "89%", "want to remain in Belmont as they age"),
]
PRIO_NUMCOL = {"crit": "var(--crimson)", "high": "#a16207", "imp": "var(--teal)"}
PRIO_SUBCOL = {"crit": "#7c1d15", "high": "#7a560f", "imp": "#10597a"}
prio_html = "".join(
  f'<div class="prio {lvl}"><span class="prio-badge">{badge}</span><div class="ico">{i}</div>'
  f'<div style="font-family:var(--serif);font-size:32px;font-weight:800;color:{PRIO_NUMCOL[lvl]};line-height:1;margin:6px 0 2px;">{stat}</div>'
  f'<div style="font-size:10.5px;color:{PRIO_SUBCOL[lvl]};margin-bottom:6px;">{statlabel}</div>'
  f'<h3>{t}</h3><p>{d}</p></div>'
  for i, t, d, lvl, badge, stat, statlabel in priorities)

wishes = [("📢", "Guest speakers", 52), ("🏋️", "Indoor exercise", 43), ("📚", "Educational courses", 40),
          ("🎨", "Arts programs", 34), ("🧘", "Wellness programs", 34)]
wish_html = "".join(
  f'<div class="wish"><span class="ico">{i}</span><span class="t">{t} <b>{v}%</b></span></div>' for i, t, v in wishes)

# circular seal ring text (letters distributed around the circumference)
_ring_text = "BELMONT · ESTABLISHED 1859 · "
_n = len(_ring_text)
seal_ring = "".join(
  f'<span style="transform:rotate({i*360/_n:.1f}deg)">{"&nbsp;" if ch==" " else ch}</span>'
  for i, ch in enumerate(_ring_text))

# Minimal script: accessible high-contrast toggle + render-date stamp (built outside the
# f-string so its JS braces are not parsed as f-string expressions).
IG_SCRIPT = (
  "<script>"
  "function toggleHC(){document.body.classList.toggle('hc');}"
  "document.addEventListener('DOMContentLoaded',function(){"
  "var g=document.getElementById('genDate');"
  "if(g)g.textContent='Rendered '+new Date().toLocaleDateString('en-US',{month:'long',day:'numeric',year:'numeric'});"
  "});"
  "</script>"
)

HTML = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Belmont's Older Adults — By the Numbers</title>{C.FONTS}
<style>{CSS}</style></head><body><div class="page">

<div class="ig-head">
 <div class="seal"><div class="seal-ring" aria-hidden="true">{seal_ring}</div><div class="b">B</div></div>
 <div class="ht"><div class="eyebrow">Town of Belmont · Council on Aging &amp; Beech Street Center</div>
  <h1>Belmont's Older Adults: By the Numbers</h1>
  <div class="sub">Key findings from the 2025 Council on Aging Needs Assessment Survey</div>
  <div class="meta">N = 1,944 residents · 30% response rate · October 2025</div></div>
 <div class="attr">Research by UMass Boston<br>Gerontology Institute</div>
</div>

<div style="background:var(--ink);padding:10px 40px;display:flex;align-items:center;gap:18px;flex-wrap:wrap;">
  <span style="font-size:11px;font-weight:700;color:#8da3c6;letter-spacing:.08em;text-transform:uppercase;white-space:nowrap;">Priority Level:</span>
  <span style="display:flex;align-items:center;gap:6px;font-size:11.5px;color:#fff;font-weight:600;">🔴 <span style="color:var(--crimson);font-weight:800;">Critical</span> — Immediate action required</span>
  <span style="display:flex;align-items:center;gap:6px;font-size:11.5px;color:#fff;font-weight:600;">🟡 <span style="color:var(--gold);font-weight:800;">High Priority</span> — Address within 12 months</span>
  <span style="display:flex;align-items:center;gap:6px;font-size:11.5px;color:#fff;font-weight:600;">🟢 <span style="color:#4ade80;font-weight:800;">Important</span> — Plan for 18–36 month implementation</span>
</div>

<div class="sec">
 <div class="sec-h"><span class="tag">Who We Are</span><span class="ln"></span></div>
 <div class="cols2">
  <div>
   <div class="demo-stat"><span class="ico">👥</span><div><span class="n">25%</span> <span class="t">of Belmont residents are age 60+</span></div></div>
   <div class="demo-stat"><span class="ico">📈</span><div><span class="n">7,250+</span> <span class="t">older residents projected by 2035</span></div></div>
   <div class="demo-stat"><span class="ico">🏠</span><div><span class="n">86%</span> <span class="t">own their home</span></div></div>
   <div class="demo-stat"><span class="ico">👤</span><div><span class="n">24%</span> <span class="t">of residents 65+ live alone</span></div></div>
   <div class="demo-stat"><span class="ico">🎓</span><div><span class="n">63%</span> <span class="t">of those 65+ hold a bachelor's or graduate degree</span></div></div>
  </div>
  <div class="popbox">
   <h4>Belmont's Aging Population: Now vs. 2035</h4>
   <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:14px;">
     <div style="background:var(--teal-light);border-radius:10px;padding:14px;border-top:3px solid var(--teal);">
       <div style="font-size:10px;font-weight:800;text-transform:uppercase;letter-spacing:.1em;color:var(--teal);margin-bottom:8px;">Belmont Today (2023)</div>
       <div style="font-family:var(--serif);font-size:28px;font-weight:800;color:var(--navy);">6,229</div>
       <div style="font-size:11px;color:var(--slate);margin-top:3px;">residents age 60+</div>
       <div style="margin-top:10px;font-size:11.5px;color:var(--ink);line-height:1.5;">
         <div>25% of total population</div><div>24% live alone</div><div>86% own their home</div>
       </div>
     </div>
     <div style="background:var(--gold-light);border-radius:10px;padding:14px;border-top:3px solid var(--gold);">
       <div style="font-size:10px;font-weight:800;text-transform:uppercase;letter-spacing:.1em;color:#a16207;margin-bottom:8px;">Belmont in 2035 (Projected)</div>
       <div style="font-family:var(--serif);font-size:28px;font-weight:800;color:var(--navy);">7,250+</div>
       <div style="font-size:11px;color:var(--slate);margin-top:3px;">residents age 60+ expected</div>
       <div style="margin-top:10px;font-size:11.5px;color:var(--ink);line-height:1.5;">
         <div>+1,021 more older residents</div><div>+16% increase from today</div><div>+37% increase from 2010</div>
       </div>
     </div>
   </div>
   <div style="background:var(--navy);color:#fff;border-radius:10px;padding:10px 14px;text-align:center;font-size:12.5px;font-weight:600;">
     <b style="color:var(--gold);">The window to act is now.</b> Every program, every service, every policy change made today will serve a growing population for decades.
   </div>
   <div class="pnote" style="margin-top:8px;">Source: U.S. Census &amp; UMass Donahue Institute projections (2030, 2035).</div>
  </div>
 </div>
</div>

<div style="height:20px;background:linear-gradient(to bottom right, #fff 50%, var(--bg) 50%);"></div>

<div class="sec">
 <div class="sec-h"><span class="tag">What Matters Most</span><span class="ln"></span></div>
 <div class="cols3">
  <div class="mbox a"><div class="ico">💛</div><div class="n">58%</div><div class="t">say remaining in Belmont is <b>very important</b> — rising to 70% among those 80+</div></div>
  <div class="mbox b"><div class="ico">🚶</div><div class="n">47%</div><div class="t">completely or very satisfied with Belmont's walkability — <b>declining to 36%</b> among those age 80+</div></div>
  <div class="mbox c"><div class="ico">⚠️</div><div class="n">31%</div><div class="t">feel local officials <b>don't</b> consider their interests</div></div>
 </div>
</div>

<div class="sec crim">
 <div class="sec-h"><span class="tag">Financial Pressures</span><span class="ln"></span></div>
 <div class="fin-head">Among residents who experienced financial difficulty in the past year (19% of all respondents):</div>
 <div class="finbar-wrap">
  <div class="finbar-scale"><span>0%</span><span>25%</span><span>50%</span><span>100%</span></div>
  {finbars}
 </div>
 <div class="fin-foot">37% of older homeowners are housing cost-burdened · 18% can't afford needed home modifications</div>
 <div class="fin-foot" style="margin-top:8px">28% of those who need home repairs cannot afford them — nearly double the rate for modifications</div>
 <div class="margin-note">
   <span class="mn-stat">$47,083</span>
   <span class="mn-text">median income for older women living alone in Belmont — vs. $103,676 for older men</span>
 </div>
</div>

<div style="height:20px;background:linear-gradient(to bottom right, var(--crimson-light) 50%, var(--navy) 50%);"></div>

<div style="background:var(--navy);padding:32px 40px;text-align:center;border-top:6px solid #fff;">
  <div style="font-family:var(--serif);font-size:52px;color:var(--gold);line-height:.8;opacity:.6;margin-bottom:8px;">"</div>
  <blockquote style="font-family:var(--serif);font-style:italic;font-size:18px;color:#fff;line-height:1.55;max-width:680px;margin:0 auto;font-weight:600;">
    My property taxes on my modest, but perfect home, are now my highest expense, by far, compared to all other expenses. I will retire in the next few months, and these taxes will be very difficult to afford on my fixed income.
  </blockquote>
  <div style="color:var(--gold);font-size:11px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;margin-top:16px;">— Belmont Resident, 2025 COA Survey</div>
</div>

<div style="height:20px;background:linear-gradient(to bottom right, var(--navy) 50%, var(--teal-light) 50%);"></div>

<div class="sec teal">
 <div class="sec-h"><span class="tag">Getting Around</span><span class="ln"></span></div>
 <div class="cols2">
  <div>
   <div class="circ-row">
    <div class="circ"><div class="ring" style="background:var(--green)"><span class="n">71%</span><span class="s">no limits</span></div><div class="cap">Drive without limitations</div></div>
    <div class="circ"><div class="ring" style="background:var(--gold)"><span class="n">20%</span><span class="s">limited</span></div><div class="cap">Drive with limitations</div></div>
    <div class="circ"><div class="ring" style="background:var(--crimson)"><span class="n">9%</span><span class="s">non-driver</span></div><div class="cap">Don't drive</div></div>
   </div>
   <div class="note-strong">55% of those age 80+ have driving limitations or don't drive</div>
  </div>
  <div>
   <div class="barrier"><span class="ico">🚶</span><div class="t"><b>Unsafe sidewalks</b> — the #1 barrier for every group</div></div>
   <div class="barrier"><span class="ico">🚌</span><div class="t">Limited public-transit coverage</div></div>
   <div class="barrier"><span class="ico">💻</span><div class="t">App / technology difficulty scheduling rides</div></div>
   <div class="barrier"><span class="ico">🕐</span><div class="t">No evening or weekend options</div></div>
   <div class="barrier"><span class="ico">👥</span><div class="t">No one to depend on for a ride</div></div>
   <div class="walk-why">🚶 <b>Why residents walk:</b> Exercise 83% · Local shops 49% · Errands 48% · Public transit 35%</div>
  </div>
 </div>
</div>

<div style="height:20px;background:linear-gradient(to bottom right, var(--teal-light) 50%, #edf2f9 50%);"></div>

<div class="sec" style="background:#edf2f9;">
  <div class="sec-h"><span class="tag" style="background:var(--navy);">Social Connection</span><span class="ln"></span></div>
  <div class="cols3">
    <div class="mbox b"><div class="ico">👥</div><div class="n">14%</div><div class="t">don't know a neighbor they can rely on for help</div></div>
    <div class="mbox c"><div class="ico">📞</div><div class="n">50%</div><div class="t">don't know who to contact in Belmont for social services</div></div>
    <div class="mbox a"><div class="ico">📅</div><div class="n">31%</div><div class="t">only get together in person monthly or less frequently</div></div>
  </div>
  <div class="margin-note" style="margin-top:16px;">
    <span class="mn-stat">43%</span>
    <span class="mn-text">of residents who have lived in Belmont 45+ years disagree that local officials consider their interests</span>
  </div>
</div>

<div style="height:20px;background:linear-gradient(to bottom right, #edf2f9 50%, var(--green-light) 50%);"></div>

<div class="sec green">
 <div class="sec-h"><span class="tag">The Beech Street Center</span><span class="ln"></span></div>
 <div style="margin-bottom:16px;">
  <div style="font-size:13px;font-weight:700;color:#1c5738;margin-bottom:12px;">Beech Street Center Participation Rate by Age — and the Unreached Gap</div>
  <div style="margin-bottom:10px;">
    <div style="display:flex;justify-content:space-between;font-size:12px;font-weight:700;color:var(--ink);margin-bottom:5px;"><span>Age 60–69</span><span style="color:var(--green)">32% participating</span></div>
    <div style="height:28px;background:#e2f5e9;border-radius:8px;overflow:hidden;display:flex;">
      <div style="width:32%;background:var(--green);display:flex;align-items:center;justify-content:center;color:#fff;font-size:11px;font-weight:800;">32%</div>
      <div style="flex:1;display:flex;align-items:center;justify-content:center;font-size:11px;color:#2d7a4f;font-weight:600;">← 68% not yet reached</div>
    </div>
  </div>
  <div style="margin-bottom:10px;">
    <div style="display:flex;justify-content:space-between;font-size:12px;font-weight:700;color:var(--ink);margin-bottom:5px;"><span>Age 70–79</span><span style="color:var(--green)">56% participating</span></div>
    <div style="height:28px;background:#e2f5e9;border-radius:8px;overflow:hidden;display:flex;">
      <div style="width:56%;background:var(--green);display:flex;align-items:center;justify-content:center;color:#fff;font-size:11px;font-weight:800;">56%</div>
      <div style="flex:1;display:flex;align-items:center;justify-content:center;font-size:11px;color:#2d7a4f;font-weight:600;">← 44% not yet reached</div>
    </div>
  </div>
  <div style="margin-bottom:4px;">
    <div style="display:flex;justify-content:space-between;font-size:12px;font-weight:700;color:var(--ink);margin-bottom:5px;"><span>Age 80+</span><span style="color:var(--green)">60% participating</span></div>
    <div style="height:28px;background:#e2f5e9;border-radius:8px;overflow:hidden;display:flex;">
      <div style="width:60%;background:var(--green);display:flex;align-items:center;justify-content:center;color:#fff;font-size:11px;font-weight:800;">60%</div>
      <div style="flex:1;display:flex;align-items:center;justify-content:center;font-size:11px;color:#2d7a4f;font-weight:600;">← 40% not yet reached</div>
    </div>
  </div>
 </div>
 <div class="bsc-foot"><b>69%</b> of NON-PARTICIPANTS don't know what the Beech Street Center offers</div>
 <div class="wishlist">{wish_html}</div>
 <div style="background:var(--navy);color:#fff;border-radius:12px;padding:14px 18px;margin-top:12px;font-size:13px;"><b style="color:var(--gold)">Key action:</b> 33% of occasional users would participate more if programs were better suited to their needs — targeted outreach + programming redesign together could transform engagement rates.</div>
</div>

<div style="height:20px;background:linear-gradient(to bottom right, var(--green-light) 50%, var(--purple-light) 50%);"></div>

<div class="sec purple">
 <div class="sec-h"><span class="tag">Caregiving</span><span class="ln"></span></div>
 <div class="cols2">
  <div class="cg-left">
   <div class="n">41%</div><div class="t">of Belmont respondents are or recently were a caregiver</div>
   <div class="n2">57%</div><div class="t">found caregiving very or somewhat challenging</div>
  </div>
  <div><div class="deter">{deter_html}</div>
   <div class="pnote" style="text-align:center;margin-top:10px">Deterioration reported by caregivers who found caregiving challenging.</div></div>
 </div>
</div>

<div style="height:20px;background:linear-gradient(to bottom right, var(--purple-light) 50%, var(--gold-light) 50%);"></div>

<div class="sec gold">
 <div class="sec-h"><span class="tag">Six Priorities for Action</span><span class="ln"></span></div>
 <div class="prio-grid">{prio_html}</div>
</div>

<div style="background:#f5f8fc;padding:10px 40px;font-size:10px;color:var(--slate);border-top:1px solid #dde5ef;">Source: Coyle, C., Mazonson, N., &amp; Somerville, C. (2025). <em>Belmont Council on Aging: Planning for the Future.</em> Center for Social and Demographic Research on Aging, UMass Boston. For the full report visit www.beechstreetcenter.org</div>

<div style="background:var(--navy);padding:26px 40px;border-top:6px solid #fff;">
  <div style="font-family:var(--serif);font-size:20px;font-weight:800;color:#fff;margin-bottom:6px;">If These Recommendations Are Implemented</div>
  <div style="font-size:12px;color:#8da3c6;margin-bottom:18px;font-style:italic;">Evidence-based outcomes based on survey data</div>
  <div style="display:grid;grid-template-columns:repeat(2,1fr);gap:12px;">
    <div style="background:rgba(255,255,255,.06);border-radius:12px;padding:16px;border-left:4px solid var(--crimson);">
      <div style="font-size:20px;margin-bottom:6px;">🏠</div>
      <div style="font-size:13px;color:#fff;font-weight:600;line-height:1.45;">More seniors can afford to <b style="color:var(--gold);">stay in Belmont</b> — expanded tax relief and repair access directly address the #1 concern of 37% of older homeowners facing cost burden.</div>
    </div>
    <div style="background:rgba(255,255,255,.06);border-radius:12px;padding:16px;border-left:4px solid var(--teal);">
      <div style="font-size:20px;margin-bottom:6px;">🚶</div>
      <div style="font-size:13px;color:#fff;font-weight:600;line-height:1.45;">Safer streets <b style="color:var(--gold);">reduce mobility barriers</b> for the 55% of residents age 80+ who already have driving limitations or don't drive at all.</div>
    </div>
    <div style="background:rgba(255,255,255,.06);border-radius:12px;padding:16px;border-left:4px solid var(--gold);">
      <div style="font-size:20px;margin-bottom:6px;">📋</div>
      <div style="font-size:13px;color:#fff;font-weight:600;line-height:1.45;">Closing the BSC awareness gap could <b style="color:var(--gold);">double participation</b> among 60–69 year-olds — the largest untapped growth segment with only 32% currently engaged.</div>
    </div>
    <div style="background:rgba(255,255,255,.06);border-radius:12px;padding:16px;border-left:4px solid var(--purple);">
      <div style="font-size:20px;margin-bottom:6px;">🤝</div>
      <div style="font-size:13px;color:#fff;font-weight:600;line-height:1.45;">Coordinated caregiver support relieves burden for the <b style="color:var(--gold);">57% of caregivers</b> who found providing care very or somewhat challenging.</div>
    </div>
  </div>
  <div style="margin-top:16px;background:rgba(200,153,42,.15);border:1px solid rgba(200,153,42,.4);border-radius:12px;padding:14px 18px;font-family:var(--serif);font-style:italic;font-size:14px;color:#fff;text-align:center;line-height:1.55;">
    "Just treat us with respect. We're part of Belmont too, Belmont is not just about kids. it's about older folks too."
    <div style="font-style:normal;font-family:var(--sans);font-size:11px;color:var(--gold);margin-top:8px;font-weight:700;letter-spacing:.06em;">— BELMONT RESIDENT, 2025 COA SURVEY</div>
  </div>
</div>

<div class="ig-foot">
 <h4>Belmont Council on Aging &amp; Beech Street Center</h4>
 <p>266 Beech Street, Belmont MA 02478 · (617) 993-2970 · <span class="gold">www.beechstreetcenter.org</span></p>
 <p>Research by the Center for Social &amp; Demographic Research on Aging, UMass Boston Gerontology Institute · October 2025</p>
 <div class="gen-line">Data as of October 2025 · Report Version 1.0 · Generated by the Center for Social &amp; Demographic Research on Aging, UMass Boston · <span id="genDate"></span></div>
</div>

</div>
<button class="aa-btn" onclick="toggleHC()" title="Toggle high-contrast accessible mode">AA</button>
{IG_SCRIPT}
</body></html>"""

def main():
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(HTML)
    print("wrote", OUT, round(len(HTML)/1024), "KB")

if __name__ == "__main__":
    main()
