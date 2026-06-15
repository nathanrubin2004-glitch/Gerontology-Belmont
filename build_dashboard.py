# -*- coding: utf-8 -*-
import json, os, html as _h
import belmont_common as C
import belmont_assets as A

D = C.DATA
OUT = os.path.join(C.HERE, "Outputs", "belmont_dashboard.html")

REC_BARS = C.REC_BARS  # evidence mini-bars per recommendation (verbatim per spec)

def quote_carousel(cid, title, quotes):
    slides = "".join(
        f'<div class="qc-slide{" active" if i==0 else ""}"><p>“{_h.escape(q)}”'
        f'<cite>— Survey Respondent</cite></p></div>'
        for i, q in enumerate(quotes))
    dots = "".join(f'<button class="qc-dot{" active" if i==0 else ""}"></button>' for i in range(len(quotes)))
    return (f'<div class="carousel-wrap fade-in"><h3 class="carousel-title">{title}</h3>'
            f'<div class="carousel" id="{cid}"><button class="qc-nav qc-prev">‹</button>'
            f'<button class="qc-nav qc-next">›</button>{slides}'
            f'<div class="qc-foot"><div class="qc-dots">{dots}</div><span class="qc-counter"></span></div></div></div>')

def recs_html():
    out = []
    for ri, r in enumerate(C.RECS):
        crit = "crit" if r["priority"] == "Critical" else ""
        bars = "".join(
            f'<div class="evbar"><div class="ev-top"><span>{lbl}</span><b>{disp}</b></div>'
            f'<div class="ev-track"><div class="ev-fill" style="width:{min(width,100)}%"></div></div></div>'
            for lbl, width, disp in REC_BARS[ri])
        acts = "".join(f"<li>{a}</li>" for a in r["actions"])
        tags = "".join(f"<span>{t}</span>" for t in r["tags"])
        out.append(
            f'<div class="rec {crit} fade-in" style="border-left-color:{r["color"]}">'
            f'<div class="rec-head"><span class="ico">{r["icon"]}</span>'
            f'<h3>{r["title"]}</h3><span class="prio {r["priority"]}">{r["priority"]}</span></div>'
            f'<p class="sum">{r["summary"]}</p>'
            f'<div class="evbars">{bars}</div>'
            f'<ul class="rec-actions">{acts}</ul>'
            f'<div class="rec-quote">“{r["quote"]}”</div>'
            f'<div class="rec-tags">{tags}</div></div>')
    return "".join(out)

BODY = f"""
<header class="hero">
 <button class="printbtn" onclick="window.print()">🖨 Print / Export</button>
 <button class="printbtn" style="right:160px;" onclick="generateSnapshot()">📄 Snapshot Report</button>
 <div class="hero-inner">
 <div><div class="eyebrow">Town of Belmont · Council on Aging &amp; Beech Street Center</div>
 <h1>Belmont Older Residents Needs Assessment</h1>
 <p class="sub">A comprehensive overview of the needs, values, and priorities of 1,944 older Belmont
 residents — October 2025.</p></div>
 <div class="attrib"><div class="seal"><div class="badge-circle">B</div>
 <div class="t1">Town of Belmont<br>Council on Aging</div></div>
 <div class="t2">Produced by the Center for Social &amp; Demographic Research on Aging — UMass Boston Gerontology Institute</div></div>
</div></header>

<div class="statband"><div class="grid g5">
 <div class="stat"><div class="n" data-count="1944">1,944</div><div class="l">Residents Responded</div></div>
 <div class="stat"><div class="n" data-count="25" data-suffix="%">25%</div><div class="l">of Belmont is Age 60+</div></div>
 <div class="stat"><div class="n" data-count="58" data-suffix="%">58%</div><div class="l">Say Remaining in Belmont is Very Important</div></div>
 <div class="stat warn"><div class="n" data-count="69" data-suffix="%">69%</div><div class="l">of Non-Participants Don't Know What the BSC Offers</div></div>
 <div class="stat"><div class="n" data-count="41" data-suffix="%">41%</div><div class="l">Currently or Recently Caregiving</div></div>
</div></div>

<div class="cohort-bar">
  <div class="wrap" style="display:flex;align-items:center;gap:10px;padding:14px 24px;flex-wrap:wrap;">
    <span style="font-size:12px;font-weight:700;color:var(--slate);letter-spacing:.06em;text-transform:uppercase;">Filter by Age Group:</span>
    <button class="cohort-btn active" data-cohort="all">All Ages</button>
    <button class="cohort-btn" data-cohort="60s">Age 60–69</button>
    <button class="cohort-btn" data-cohort="70s">Age 70–79</button>
    <button class="cohort-btn" data-cohort="80plus">Age 80+</button>
    <span class="cohort-note" id="cohortNote" style="margin-left:auto;font-size:12px;color:var(--slate);font-style:italic;"></span>
  </div>
</div>

<div class="section-summary-bar" id="sectionSummaryBar">
  <span class="ssb-section" id="ssbSection">Community Profile &amp; Values</span>
  <span class="ssb-divider">|</span>
  <span class="ssb-finding" id="ssbFinding">89% say remaining in Belmont is very or somewhat important</span>
  <span class="ssb-count" id="ssbCount">6 charts</span>
</div>

<div class="wrap">
 <div class="kpis">
  <div class="kpi crim fade-in"><div class="bar"></div><div class="l">Top Financial Concern</div><div class="n" data-count="55" data-suffix="%">55%</div><div class="s">Couldn't afford home maintenance · Q41</div><div class="kpi-foot">Based on survey write-in and full-survey responses — see methodology note in footer.</div></div>
  <div class="kpi teal fade-in"><div class="bar"></div><div class="l">Top Transportation Barrier</div><div class="n sm">Unsafe<br>sidewalks</div><div class="s">#1 barrier for every driving group · Q14</div><div class="kpi-foot">Based on survey write-in and full-survey responses — see methodology note in footer.</div></div>
  <div class="kpi navy fade-in"><div class="bar"></div><div class="l">Top Program Priority</div><div class="n" data-count="52" data-suffix="%">52%</div><div class="s">Guest speakers &amp; lectures · Q33</div><div class="kpi-foot">Based on survey write-in and full-survey responses — see methodology note in footer.</div></div>
  <div class="kpi gold fade-in"><div class="bar"></div><div class="l">Top COA Barrier</div><div class="n" data-count="69" data-suffix="%">69%</div><div class="s">Unaware of what's offered · Q31</div><div class="kpi-foot">Based on survey write-in and full-survey responses — see methodology note in footer.</div></div>
  <div class="kpi purple fade-in"><div class="bar"></div><div class="l">Caregivers in Community</div><div class="n" data-count="41" data-suffix="%">41%</div><div class="s">Currently or recently caregiving · Q25</div><div class="kpi-foot">Based on survey write-in and full-survey responses — see methodology note in footer.</div></div>
 </div>

 <div class="sources-legend fade-in">
   <span class="sl-label">Data Sources:</span>
   <span class="sl-item"><span class="badge survey">Survey</span> 1,944 Belmont residents age 60+ · April–May 2025 · 30% response rate</span>
   <span class="sl-sep">·</span>
   <span class="sl-item"><span class="badge acs">ACS</span> U.S. Census American Community Survey 2019–2023</span>
   <span class="sl-sep">·</span>
   <span class="sl-item"><span class="badge donahue">Donahue</span> UMass Donahue Institute Population Projections</span>
 </div>

 <div class="heatmap-wrap fade-in">
  <div class="heatmap-head">
    <span class="heatmap-title">Priority Heat Map</span>
    <span class="heatmap-sub">Urgency intensity based on survey data — darker = higher urgency</span>
  </div>
  <div class="heatmap-bar">
    <div class="hm-seg" style="flex:37;background:#7c1d15;" title="Housing &amp; Financial Security: 37% cite cost as top concern">
      <span class="hm-label">🏠 Housing</span><span class="hm-pct">37%</span>
    </div>
    <div class="hm-seg" style="flex:30;background:#a63228;" title="Transportation &amp; Walkability: 30%+ cite unsafe sidewalks">
      <span class="hm-label">🚶 Walkability</span><span class="hm-pct">30%+</span>
    </div>
    <div class="hm-seg" style="flex:22;background:#c8992a;" title="BSC Programming: 22% would attend with program changes">
      <span class="hm-label">📋 BSC Programs</span><span class="hm-pct">22%</span>
    </div>
    <div class="hm-seg" style="flex:18;background:#6b4fa8;" title="Caregiving: 57% of caregivers found it challenging">
      <span class="hm-label">🤝 Caregiving</span><span class="hm-pct">57%</span>
    </div>
    <div class="hm-seg" style="flex:14;background:#2b7a9e;" title="Civic Inclusion: 31% feel unheard by officials">
      <span class="hm-label">📣 Inclusion</span><span class="hm-pct">31%</span>
    </div>
    <div class="hm-seg" style="flex:10;background:#2d7a4f;" title="Age-Friendly Integration: 89% want to remain; growing population">
      <span class="hm-label">🌐 Age-Friendly</span><span class="hm-pct">89% want to stay</span>
    </div>
  </div>
  <div class="heatmap-legend">
    <span>Less urgent</span>
    <div class="hm-grad"></div>
    <span>Most urgent</span>
  </div>
 </div>

 <!-- ===================== SECTION 1 ===================== -->
 <div class="seclabel gold"><div class="t">Section 1</div><h2>Community Profile &amp; Values</h2>
  <p>What older residents treasure about Belmont — and how connected and considered they feel.</p></div>
 <div class="cardgrid s-gold">
  <div class="card span2 fade-in cohort-filterable"><div class="card-head"><h3 id="dh_importance">Importance of Remaining in Belmont</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">How important is it to you to remain living in Belmont as you get older?</div>
   <div class="chart-box" style="height:380px"><canvas id="cImportance"></canvas></div>
   <div class="insight gold">💛 <b>89%</b> of all respondents say remaining in Belmont is very or somewhat important — rising to <b>92%</b> among those age 80+.</div></div>

  <div class="card fade-in"><div class="card-head"><h3>Length of Residence</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">How long have you lived in Belmont?</div>
   <div class="chart-box" style="height:300px"><canvas id="cRes"></canvas></div>
   <div class="card-foot"><span class="hint"><b>51%</b> have lived in Belmont 35+ years</span></div></div>

  <div class="card fade-in"><div class="card-head"><h3>Do Town Officials Consider Older Residents?</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">“Local town officials consider the interests and concerns of older residents.” — by length of residence</div>
   <div class="chart-box" style="height:320px"><canvas id="cOfficials"></canvas></div>
   <div class="insight warn">⚠ <b>43%</b> of residents who have lived in Belmont 45+ years disagree that officials consider their interests — the highest skepticism of any group.</div></div>

  <div class="card fade-in"><div class="card-head"><h3>Know Who to Contact for Services</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Would you know whom to contact in Belmont for help accessing social services?</div>
   <div class="chart-box" style="height:280px"><canvas id="cContact"></canvas></div>
   <span class="redbadge">⚠ 50% of ALL respondents don't know whom to contact — 57% of those in their 60s</span></div>

  <div class="card fade-in"><div class="card-head"><h3>Growth of Belmont's 60+ Population</h3><span class="badge acs">ACS</span><span class="badge donahue">Donahue</span></div>
   <div class="card-q">Belmont residents age 60 and older — actual and projected</div>
   <div class="chart-box" style="height:300px"><canvas id="cPop"></canvas></div>
   <div class="insight green">📈 Belmont's older adult population is projected to grow <b>37%</b> between 2010 and 2035 — from 5,308 to 7,250 residents.</div></div>

  <div class="card fade-in"><div class="card-head"><h3>Employment Status by Age</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Current employment status, by age group</div>
   <div class="chart-box" style="height:300px"><canvas id="cEmploy"></canvas></div>
   <div class="insight teal">💼 <b>41%</b> of respondents in their 60s still work full-time — a key reason why evening and weekend programming at the BSC matters.</div></div>
 </div>

 {quote_carousel("carValue", "In Their Own Words: What Residents Value", C.DASH_QUOTES["value"])}

 <!-- ===================== SECTION 2 ===================== -->
 <div class="seclabel crim"><div class="t">Section 2</div><h2>Housing &amp; Financial Security</h2>
  <p>The financial pressures and housing barriers that shape whether residents can age in place.</p></div>
 <div class="cardgrid s-crim">
  <div class="card span2 fade-in"><div class="card-head"><h3>Financial Hardship — What Residents Couldn't Afford</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">In the past 12 months, was there a time you did not have money for the following?</div>
   <div class="chart-box" style="height:400px"><canvas id="cHardship"></canvas></div>
   <p class="footnote">Among the 19% of respondents (n=372) who reported financial difficulty in the past 12 months.</p>
   <div class="compare-badge">
     <span class="cb-label">📊 Context</span>
     <div class="cb-row"><span>Median income, older women living alone</span><span class="cb-vals"><b style="color:var(--crimson)">$47,083</b> vs. older men <b style="color:var(--teal)">$103,676</b></span></div>
   </div></div>

  <div class="card fade-in"><div class="card-head"><h3>Home Modification Need</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Does your residence need modifications (grab bars, railings) to live safely for 5 years?</div>
   <div class="chart-box" style="height:280px"><canvas id="cMods"></canvas></div>
   <span class="redbadge">⚠ 18% of those who need modifications cannot afford them</span></div>

  <div class="card fade-in"><div class="card-head"><h3>Home Repair Need</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Does your residence need repairs (roof, electrical, HVAC) to live safely for 5 years?</div>
   <div class="chart-box" style="height:280px"><canvas id="cRepairs"></canvas></div>
   <span class="redbadge">⚠ 28% who need repairs cannot afford them — double the rate for modifications</span></div>

  <div class="card span2 fade-in"><div class="card-head"><h3>Preferred Future Housing Type</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">If you needed to move in the next 5 years, what housing would you prefer? (by age)</div>
   <div class="chart-box" style="height:420px"><canvas id="cHousing"></canvas></div>
   <div class="insight teal">🏡 Respondents 80+ strongly prefer <b>assisted living/CCRC (30%)</b> and <b>senior independent living (29%)</b> — contrasting with those in their 60s, half of whom prefer a smaller single-family home (50%).</div></div>

  <div class="card fade-in"><div class="card-head"><h3>Housing Cost Burden</h3><span class="badge acs">ACS</span></div>
   <div class="card-q">Share spending 30%+ of income on housing, by tenure (ACS 2019–2023)</div>
   <div class="chart-box" style="height:300px"><canvas id="cBurden"></canvas></div>
   <div class="card-foot"><span class="hint"><b>37%</b> of older homeowners and <b>52%</b> of older renters are cost-burdened</span></div>
   <div class="compare-badge">
     <span class="cb-label">📊 Belmont vs. Massachusetts</span>
     <div class="cb-row"><span>Older homeowners cost-burdened</span><span class="cb-vals"><b style="color:var(--crimson)">Belmont: 37%</b> · <b style="color:var(--slate)">MA avg: 31%</b></span></div>
     <div class="cb-row"><span>Older renters cost-burdened</span><span class="cb-vals"><b style="color:var(--crimson)">Belmont: 52%</b> · <b style="color:var(--slate)">MA avg: 46%</b></span></div>
   </div></div>
 </div>

 {quote_carousel("carConcern", "In Their Own Words: Greatest Concerns", C.DASH_QUOTES["concern"])}

 <!-- ===================== SECTION 3 ===================== -->
 <div class="seclabel teal"><div class="t">Section 3</div><h2>Transportation &amp; Walkability</h2>
  <p>How residents get around — and the mobility barriers that grow with age.</p></div>
 <div class="cardgrid s-teal">
  <div class="card span2 fade-in cohort-filterable"><div class="card-head"><h3 id="dh_driving">Driving Status by Age</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Which best describes your driving status?</div>
   <div class="chart-box" style="height:300px"><canvas id="cDriving"></canvas></div>
   <div class="insight gold">🚗 <b>55%</b> of respondents age 80+ have driving limitations or don't drive at all.</div></div>

  <div class="card span2 fade-in"><div class="card-head"><h3>Transportation Difficulties — by Driving Status</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Difficulties getting needed transportation, among those with ≥1 difficulty</div>
   <div class="chart-box" style="height:380px"><canvas id="cDiff"></canvas></div>
   <div class="insight teal">🚶 <b>Lack of maintained sidewalks</b> is the #1 barrier — affecting non-drivers (52%), limited drivers (43%), and even unrestricted drivers (30%).</div></div>

  <div class="card fade-in cohort-filterable"><div class="card-head"><h3 id="dh_walk">Walkability Satisfaction by Age</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">How satisfied are you with the walkability of Belmont?</div>
   <div class="chart-box" style="height:300px"><canvas id="cWalk"></canvas></div>
   <div class="insight warn">⚠ Dissatisfaction rises with age: <b>14%</b> (60s) → <b>20%</b> (70s) → <b>24%</b> (80+).</div></div>

  <div class="card fade-in"><div class="card-head"><h3>Primary Transportation Modes</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Primary ways respondents meet their transportation needs (top modes)</div>
   <div class="chart-box" style="height:330px"><canvas id="cModes"></canvas></div></div>

  <div class="card fade-in"><div class="card-head"><h3>Missed Medical Appointments</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Had to miss, cancel, or reschedule a medical appointment for lack of transportation</div>
   <div class="chart-box" style="height:260px"><canvas id="cMissed"></canvas></div>
   <span class="redbadge">⚠ 18% of those who can't drive have missed a medical appointment</span></div>

  <div class="card span2 fade-in"><div class="card-head"><h3>Why Residents Walk in Belmont</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">What are the reasons that you walk in Belmont?</div>
   <div class="chart-box" style="height:360px"><canvas id="cWalkReasons"></canvas></div>
   <div class="insight green">🚶 <b>Exercise (83%)</b> and local business access (49%) are the top reasons for walking — making walkable, safe streets a health and economic priority.</div></div>
 </div>

 <!-- ===================== SECTION 4 ===================== -->
 <div class="seclabel purple"><div class="t">Section 4</div><h2>Health, Disability &amp; Caregiving</h2>
  <p>Changing physical and psychological conditions — and the residents providing care.</p></div>
 <div class="cardgrid s-purple">
  <div class="card fade-in"><div class="card-head"><h3>Disability &amp; Impairment by Age</h3><span class="badge survey">Survey</span><span class="badge acs">ACS</span></div>
   <div class="card-q">Community-limiting impairment (survey) &amp; disability count (ACS 65+)</div>
   <div class="chart-box" style="height:180px"><canvas id="cImpair"></canvas></div>
   <div class="chart-box" style="height:190px;margin-top:6px"><canvas id="cAcsDis"></canvas></div>
   <div class="insight purple">♿ <b>1 in 4</b> Belmont residents 65+ have at least one disability — rising to <b>31%</b> among survey respondents 80+.</div></div>

  <div class="card fade-in"><div class="card-head"><h3>Caregiving Rates by Age</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Currently or in the past 5 years provided care to a disabled or frail person</div>
   <div class="chart-box" style="height:280px"><canvas id="cCare"></canvas></div>
   <div class="insight gold">🤝 <b>41%</b> of all Belmont respondents are or have recently been a caregiver.</div></div>

  <div class="card span2 fade-in"><div class="card-head"><h3>Caregiver Burden &amp; Deterioration</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Effects experienced by caregivers — challenging vs. easy experiences</div>
   <div class="chart-box" style="height:320px"><canvas id="cDeter"></canvas></div>
   <div class="insight warn">⚠ <b>50%</b> of caregivers who found caregiving challenging reported their social life deteriorated — five times the rate of those who found it easy.</div></div>

  <div class="card fade-in"><div class="card-head"><h3>Most Valuable Caregiver Supports</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Supports that were, or would have been, most valuable</div>
   <div class="chart-box" style="height:320px"><canvas id="cSupports"></canvas></div>
   <p class="footnote">Among respondents who provided care in the past 5 years.</p></div>

  <div class="card fade-in"><div class="card-head"><h3>Care Recipient Conditions</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Conditions experienced by the person cared for (size = share)</div>
   <div class="wordcloud" id="wcCond"></div></div>

  <div class="card fade-in"><div class="card-head"><h3>Substance Misuse</h3><span class="badge survey">Survey</span></div>
   <div class="bigstat"><div class="big">25%</div>
    <div class="cap">have been affected by substance misuse — themselves, friends, or family</div>
    <div class="sub">Rising to <b>32%</b> among respondents in their 60s</div></div></div>

  <div class="card fade-in"><div class="card-head"><h3>Who Lacks Sufficient Help</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Share who do NOT have sufficient help to meet their needs</div>
   <div class="chart-box" style="height:300px"><canvas id="cHelp"></canvas></div>
   <div class="insight warn">⚠ <b>15%</b> of residents with an impairment — nearly 1 in 6 — do not have enough help to meet their needs.</div></div>

  <div class="card span2 fade-in"><div class="card-head"><h3>How Challenging is Caregiving?</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">How challenging was it to provide care and meet your other responsibilities? (by age)</div>
   <div class="chart-box" style="height:300px"><canvas id="cCareDiff"></canvas></div>
   <div class="insight warn">⚠ <b>66%</b> of caregivers in their 60s found it very or somewhat challenging — higher than any other age group.</div></div>
 </div>

 <!-- ===================== SECTION 5 ===================== -->
 <div class="seclabel green"><div class="t">Section 5</div><h2>The Beech Street Center — Engagement &amp; Programs</h2>
  <p>How residents use the Center, what holds them back, and what they want more of.</p></div>
 <div class="cardgrid s-green">
  <div class="card fade-in"><div class="card-head"><h3>BSC Participation by Age</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Have used programs or services offered by the Beech Street Center</div>
   <div class="chart-box" style="height:280px"><canvas id="cPart"></canvas></div>
   <div class="insight green">📈 Participation nearly doubles between the 60s (32%) and 70s (56%) — the 60s are the greatest untapped growth opportunity.</div></div>

  <div class="card fade-in"><div class="card-head"><h3>Participation Frequency</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">How frequently do you use the Center? (among participants)</div>
   <div class="chart-box" style="height:300px"><canvas id="cFreq"></canvas></div></div>

  <div class="card span2 fade-in"><div class="card-head"><h3>Barriers to Participation — by User Type</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Factors that limit how often respondents attend the Center</div>
   <div class="chart-box" style="height:400px"><canvas id="cBarriers"></canvas></div>
   <div class="insight warn">⚠ <b>69%</b> of non-participants don't know what the BSC offers — the single greatest engagement gap.</div></div>

  <div class="card span2 fade-in"><div class="card-head"><h3>What Would Increase Participation</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">“I would be more likely to use the Center if…”</div>
   <div class="chart-box" style="height:380px"><canvas id="cFac"></canvas></div>
   <div class="insight green">✓ <b>42%</b> of non-participants would participate if they had more knowledge about programs.</div></div>

  <div class="card span2 fade-in"><div class="card-head"><h3>Program Expansion Priorities</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Programs respondents would prioritize expanding (tile size = share)</div>
   <div class="treemap" id="tmPrograms"></div>
   <div class="tm-legend">
    <span><i style="background:var(--teal)"></i>Fitness</span>
    <span><i style="background:var(--navy)"></i>Education</span>
    <span><i style="background:var(--gold)"></i>Social</span>
    <span><i style="background:var(--purple)"></i>Wellness</span>
    <span><i style="background:var(--green)"></i>Arts</span></div></div>

  <div class="card fade-in"><div class="card-head"><h3>Service Expansion Priorities</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Services respondents would prioritize expanding</div>
   <div class="chart-box" style="height:320px"><canvas id="cServices"></canvas></div></div>

  <div class="card fade-in"><div class="card-head"><h3>Preferred Information Sources</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Where respondents prefer to find information about the Center</div>
   <div class="chart-box" style="height:330px"><canvas id="cInfo"></canvas></div>
   <div class="insight gold">📰 The <b>Belmont Voice (59%)</b> and print newsletter (44%) remain the top sources — print media still matters for this population.</div></div>

  <div class="card span2 fade-in"><div class="card-head"><h3>Technology Confidence</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">How confident do you feel about the following online activities?</div>
   <div class="chart-box" style="height:320px"><canvas id="cTech"></canvas></div>
   <div class="insight warn">⚠ <b>30%</b> of respondents are not confident or need more practice staying safe online.</div></div>
 </div>

 {quote_carousel("carBSC", "In Their Own Words: Beech Street Center", C.DASH_QUOTES["bsc"])}

 <!-- ===================== SECTION 6 ===================== -->
 <div class="seclabel navy"><div class="t">Section 6</div><h2>Inclusion &amp; Social Connection</h2>
  <p>Whether residents feel they belong — and the social ties that sustain them.</p></div>
 <div class="cardgrid s-navy">
  <div class="card fade-in"><div class="card-head"><h3>Feeling Excluded — by Reason</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Reasons respondents felt excluded in Belmont over the past 5 years</div>
   <div class="chart-box" style="height:280px"><canvas id="cExcl"></canvas></div>
   <p class="footnote">Among the 23% of respondents who reported feeling excluded in the past 5 years.</p></div>

  <div class="card fade-in"><div class="card-head"><h3>Social Contact Frequency</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">How often do you connect with family, friends, or neighbors? (by mode)</div>
   <div class="chart-box" style="height:300px"><canvas id="cSocial"></canvas></div>
   <p class="footnote">13% of respondents 80+ never or rarely use email/social media, vs. 4% of those in their 60s — a digital divide.</p></div>

  <div class="card fade-in"><div class="card-head"><h3>Know a Nearby Neighbor to Rely On</h3><span class="badge survey">Survey</span></div>
   <div class="card-q">Do you know someone living close by you can rely on for help?</div>
   <div class="chart-box" style="height:280px"><canvas id="cNeighbor"></canvas></div>
   <span class="redbadge">⚠ 14% — nearly 1 in 7 — have no one nearby to depend on</span></div>
 </div>

 <!-- ===================== SECTION 7 ===================== -->
 <div class="seclabel gold"><div class="t">Section 7</div><h2>Evidence-Based Recommendations</h2>
  <p>Six priorities derived from 1,944 survey responses, demographic analysis, and resident focus groups.</p></div>
 <div class="recgrid">{recs_html()}</div>
</div>

<footer><div class="fwrap">
 <h4>Town of Belmont · Council on Aging &amp; Beech Street Senior Center</h4>
 <div class="meta">Needs Assessment Report · October 2025 · Center for Social &amp; Demographic Research on Aging, UMass Boston Gerontology Institute</div>
 <p class="note"><b style="color:#cfdcf0">Methodology.</b> Survey data: 1,944 responses from Belmont residents age 60+,
 mailed survey with a 30% response rate, April–May 2025 (14% completed online, 86% by mail). Demographic data:
 U.S. Census Bureau American Community Survey 2019–2023 and UMass Donahue Institute population projections.
 Report produced by the Center for Social and Demographic Research on Aging, UMass Boston Gerontology Institute,
 October 2025. Percentages for “check all that apply” items may exceed 100%.</p>
 <div class="gen-line">Data as of October 2025 · Report Version 1.0 · Generated by the Center for Social &amp; Demographic Research on Aging, UMass Boston · <span id="genDate"></span></div>
</div></footer>

<button class="aa-btn" onclick="toggleHC()" title="Toggle high-contrast accessible mode">AA</button>
"""

DASH_CSS = r"""
/* ---- cohort filter bar ---- */
.cohort-bar { background: #fff; border-bottom: 2px solid var(--border); position: sticky; top: 0; z-index: 90; box-shadow: 0 2px 10px rgba(26,58,107,.07); }
.cohort-btn { background: var(--bg); border: 1.5px solid var(--border); color: var(--slate); font-family: var(--sans); font-size: 12.5px; font-weight: 600; padding: 7px 16px; border-radius: 20px; cursor: pointer; transition: .18s ease; }
.cohort-btn:hover { border-color: var(--teal); color: var(--teal); }
.cohort-btn.active { background: var(--navy); color: #fff; border-color: var(--navy); }
/* ---- section summary sticky bar ---- */
.section-summary-bar { position: sticky; top: 52px; z-index: 80; background: var(--navy); color: #fff; padding: 9px 24px; display: flex; align-items: center; gap: 18px; font-size: 12.5px; transition: opacity .2s ease; min-height: 38px; flex-wrap: wrap; }
.ssb-section { font-family: var(--serif); font-weight: 700; font-size: 14px; color: var(--gold); }
.ssb-divider { opacity: .35; }
.ssb-finding { color: #cfe0f4; font-style: italic; }
.ssb-count { background: rgba(255,255,255,.12); border-radius: 6px; padding: 2px 8px; font-size: 11px; font-weight: 700; }
/* ---- priority heat map ---- */
.heatmap-wrap { margin: 24px 0 8px; background: var(--card); border-radius: 18px; padding: 20px 22px; box-shadow: 0 3px 14px rgba(26,58,107,.06); }
.heatmap-head { display: flex; align-items: baseline; gap: 14px; margin-bottom: 14px; flex-wrap: wrap; }
.heatmap-title { font-family: var(--serif); font-size: 18px; font-weight: 800; color: var(--navy); }
.heatmap-sub { font-size: 12px; color: var(--slate); }
.heatmap-bar { display: flex; border-radius: 12px; overflow: hidden; height: 72px; gap: 2px; }
.hm-seg { display: flex; flex-direction: column; align-items: center; justify-content: center; color: #fff; cursor: default; transition: filter .18s ease; min-width: 0; padding: 6px 4px; text-align: center; }
.hm-seg:hover { filter: brightness(1.15); }
.hm-label { font-size: 11.5px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 100%; }
.hm-pct { font-family: var(--serif); font-weight: 800; font-size: 15px; margin-top: 3px; }
.heatmap-legend { display: flex; align-items: center; gap: 10px; margin-top: 10px; font-size: 11px; color: var(--slate); }
.hm-grad { flex: 1; height: 6px; border-radius: 4px; background: linear-gradient(90deg, #2d7a4f, #2b7a9e, #6b4fa8, #c8992a, #a63228, #7c1d15); }
/* ---- comparison badges ---- */
.compare-badge { margin-top: 12px; background: #f0f4fa; border-radius: 12px; padding: 12px 16px; border-left: 4px solid var(--navy); }
.cb-label { font-size: 11px; font-weight: 700; color: var(--navy); text-transform: uppercase; letter-spacing: .06em; display: block; margin-bottom: 8px; }
.cb-row { display: flex; justify-content: space-between; align-items: center; font-size: 12.5px; color: var(--ink); padding: 4px 0; border-bottom: 1px solid #e2e8f0; gap: 12px; flex-wrap: wrap; }
.cb-row:last-child { border-bottom: none; }
.cb-vals { font-weight: 600; }
/* ---- copy-this-finding ---- */
.count-up { display: inline-block; }
.insight { position: relative; }
.copy-btn { position: absolute; top: 8px; right: 10px; background: transparent; border: 1.5px solid rgba(0,0,0,.15); border-radius: 7px; padding: 3px 8px; font-size: 10.5px; font-weight: 700; color: var(--slate); cursor: pointer; font-family: var(--sans); transition: .15s ease; }
.copy-btn:hover { background: var(--navy); color: #fff; border-color: var(--navy); }
.copy-btn.copied { background: var(--green); color: #fff; border-color: var(--green); }
.cohort-indicator { }
/* ---- Enhancement 1: snapshot report ---- */
.snapshot-overlay { position:fixed;inset:0;background:rgba(15,20,40,.7);z-index:2000;display:none;align-items:center;justify-content:center; }
.snapshot-overlay.open { display:flex; }
.snapshot-box { background:#fff;border-radius:20px;width:min(820px,94vw);max-height:88vh;overflow-y:auto;box-shadow:0 24px 60px rgba(0,0,0,.35);display:flex;flex-direction:column; }
.snapshot-head { background:var(--navy);color:#fff;padding:20px 26px;border-radius:20px 20px 0 0;display:flex;justify-content:space-between;align-items:center;flex-shrink:0; }
.snapshot-head h2 { font-family:var(--serif);font-size:20px;font-weight:800; }
.snapshot-close { background:transparent;border:1.5px solid rgba(255,255,255,.5);color:#fff;border-radius:8px;padding:5px 12px;cursor:pointer;font-size:13px;font-family:var(--sans); }
.snapshot-body { padding:26px 28px;flex:1; }
.snap-title { font-family:var(--serif);font-size:28px;font-weight:800;color:var(--navy);margin-bottom:4px; }
.snap-sub { font-size:13px;color:var(--slate);margin-bottom:22px; }
.snap-kpis { display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:22px; }
.snap-kpi { border-radius:14px;padding:16px;text-align:center; }
.snap-kpi .sk-n { font-family:var(--serif);font-size:32px;font-weight:800;line-height:1; }
.snap-kpi .sk-l { font-size:11.5px;font-weight:600;margin-top:5px; }
.snap-findings { display:flex;flex-direction:column;gap:10px;margin-bottom:22px; }
.snap-finding { border-radius:12px;padding:13px 16px;font-size:13.5px;line-height:1.5; }
.snap-recs { display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin-bottom:22px; }
.snap-rec { border-radius:12px;padding:14px;border-left:5px solid; }
.snap-rec h4 { font-family:var(--serif);font-size:15px;font-weight:800;color:var(--navy);margin-bottom:5px; }
.snap-rec p { font-size:12px;color:#3a4757;line-height:1.45; }
.snap-footer { border-top:1px solid var(--border);padding-top:14px;font-size:11px;color:var(--slate);text-align:center; }
.snap-print-btn { display:block;width:100%;background:var(--navy);color:#fff;border:none;border-radius:10px;padding:12px;font-family:var(--sans);font-size:14px;font-weight:700;cursor:pointer;margin-top:16px;transition:.18s ease; }
.snap-print-btn:hover { background:var(--teal); }
/* ---- Enhancement 3: cohort filter diff badges ---- */
.diff-badge { display:inline-flex;align-items:center;gap:4px;font-size:11px;font-weight:800;padding:3px 8px;border-radius:6px;margin-left:8px;vertical-align:middle; }
.diff-badge.up { background:#d4f0e1;color:#1c5738; }
.diff-badge.down { background:var(--crimson-light);color:#7c1d15; }
.diff-badge.same { background:#eef2f9;color:var(--slate); }
/* ---- Enhancement 5: data sources legend ---- */
.sources-legend { display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:10px 0 4px;font-size:12px;color:var(--slate); }
.sl-label { font-weight:700;color:var(--navy);text-transform:uppercase;letter-spacing:.06em;font-size:11px; }
.sl-item { display:inline-flex;align-items:center;gap:6px; }
.sl-sep { color:var(--border); }
@media(max-width:768px){
 .snap-kpis { grid-template-columns: repeat(2,1fr); }
 .snap-recs { grid-template-columns: 1fr; }
}
"""

INIT = """
const D = __DATA__;
const G='var(--green)',GO='var(--gold)',CR='var(--crimson)',SL='var(--slate)',TE='var(--teal)',NV='var(--navy)',PU='var(--purple)';

function ageSeries(obj,keys){return keys.map(k=>({label:k,data:obj[k],color:AGECOL[k]}));}

// ---- Section 1
multiBar('cImportance', D.q2_importance.levels,
 ['Age 60–69','Age 70–79','Age 80+'].map(k=>({label:k,data:D.q2_importance[k],color:AGECOL[k]})),
 {horizontal:true,max:80,labelLen:20});
donut('cRes', D.q1_residence.map(d=>({label:d.label,value:d.value})), {legend:'right'});
multiBar('cOfficials', D.q5_officials.groups,
 [{label:'Agree',data:D.q5_officials['Strongly agree / Agree'],color:G},
  {label:'Neither',data:D.q5_officials['Neither agree nor disagree'],color:SL},
  {label:'Disagree',data:D.q5_officials['Disagree / Strongly disagree'],color:CR}],
 {horizontal:true,stacked:true});
donut('cContact', [{label:'Yes — know who to contact',value:50,color:TE},{label:'No — do not know',value:50,color:CR}],
 {centerText:'50%',centerSub:'don\\'t know',centerColor:'var(--crimson)'});
vbarN('cPop', [{label:'2010',value:5308,color:TE},{label:'2020',value:6229,color:NV},
 {label:'2030 (proj.)',value:6999,color:'#e3c272'},{label:'2035 (proj.)',value:7250,color:'#e3c272'}], {maxY:8000});
multiBar('cEmploy', D.q38_employment.groups,
 [{label:'Full-time',data:D.q38_employment['Full-time'],color:TE},
  {label:'Part-time',data:D.q38_employment['Part-time'],color:GO},
  {label:'Retired',data:D.q38_employment['Retired'],color:NV}],
 {horizontal:false,maxY:100});

// ---- Section 2
hbar('cHardship', D.q41_hardship, {color:CR, labelLen:26, max:60});
donut('cMods', D.q9_modifications, {});
donut('cRepairs', D.q10_repairs, {});
multiBar('cHousing', D.q11_housing.types,
 ['Age 60–69','Age 70–79','Age 80+'].map(k=>({label:k,data:D.q11_housing[k],color:AGECOL[k]})),
 {horizontal:true,max:55,labelLen:26});
multiBar('cBurden', D.cost_burden.groups,
 [{label:'Homeowners',data:D.cost_burden.Homeowners,color:TE},{label:'Renters',data:D.cost_burden.Renters,color:CR}],
 {horizontal:false,maxY:60});

// ---- Section 3
multiBar('cDriving', D.q13_driving.groups,
 [{label:'Drives, no limitations',data:D.q13_driving['Drives, no limitations'],color:G},
  {label:'Drives with some limitations',data:D.q13_driving['Drives with some limitations'],color:GO},
  {label:'Does not drive',data:D.q13_driving['Does not drive'],color:CR}],
 {horizontal:true,stacked:true});
multiBar('cDiff', D.q14_difficulties.barriers,
 [{label:'Does not drive',data:D.q14_difficulties['Does not drive'],color:CR},
  {label:'Drives w/ limits',data:D.q14_difficulties['Drives w/ limits'],color:GO},
  {label:'Drives, no limits',data:D.q14_difficulties['Drives, no limits'],color:TE}],
 {horizontal:true,max:60,labelLen:30});
multiBar('cWalk', D.q16_walk.groups,
 [{label:'Completely / Very satisfied',data:D.q16_walk['Completely / Very satisfied'],color:G},
  {label:'Somewhat satisfied',data:D.q16_walk['Somewhat satisfied'],color:GO},
  {label:'Slightly / Not at all',data:D.q16_walk['Slightly / Not at all satisfied'],color:CR}],
 {horizontal:true,stacked:true});
hbar('cModes', D.q12_modes, {color:TE, labelLen:24, max:95});
vbar('cMissed', D.q15_missed.groups.map((g,i)=>({label:g,value:D.q15_missed.values[i],
 color:[TE,GO,CR][i]})), {maxY:24});
hbar('cWalkReasons', D.q17_walk_reasons, {color:G, labelLen:28, max:90});

// ---- Section 4
vbar('cImpair', D.q21_impairment.map((d,i)=>({label:d.label,value:d.value,color:i===2?CR:PU})), {maxY:40});
donut('cAcsDis', D.acs_disability, {legend:'right',cutout:'58%'});
vbar('cCare', D.q25_caregiving.map(d=>({label:d.label,value:d.value,color:GO})), {maxY:60});
multiBar('cDeter', D.q27_deterioration.areas,
 [{label:'Found caregiving challenging',data:D.q27_deterioration['Found caregiving challenging'],color:CR},
  {label:'Found it easy / neutral',data:D.q27_deterioration['Found it easy / neutral'],color:SL}],
 {horizontal:true,max:60,labelLen:26});
hbar('cSupports', D.q29_supports, {color:PU, labelLen:26, max:45});
wordcloud(document.getElementById('wcCond'), D.q28_conditions);
vbar('cHelp', D.q22_help.map(d=>({label:d.label,value:d.value,color:CR})), {maxY:20});
multiBar('cCareDiff', D.q26_difficulty.groups,
 [{label:'Very / somewhat easy',data:D.q26_difficulty['Very / somewhat easy'],color:G},
  {label:'Neither',data:D.q26_difficulty['Neither easy nor challenging'],color:SL},
  {label:'Very / somewhat challenging',data:D.q26_difficulty['Very / somewhat challenging'],color:CR}],
 {horizontal:true,stacked:true});

// ---- Section 5
vbar('cPart', D.q30_participation.map(d=>({label:d.label,value:d.value,color:G})), {maxY:70});
donut('cFreq', D.q30_frequency.map(d=>({label:d.label,value:d.value})), {});
multiBar('cBarriers', D.q31_barriers.barriers,
 [{label:'Regular use',data:D.q31_barriers['Regular use'],color:G},
  {label:'A few times a year',data:D.q31_barriers['A few times a year'],color:GO},
  {label:'Never',data:D.q31_barriers['Never'],color:CR}],
 {horizontal:true,max:75,labelLen:28});
multiBar('cFac', D.q32_facilitators.facilitators,
 [{label:'Regular use',data:D.q32_facilitators['Regular use'],color:G},
  {label:'A few times a year',data:D.q32_facilitators['A few times a year'],color:GO},
  {label:'Never',data:D.q32_facilitators['Never'],color:CR}],
 {horizontal:true,max:48,labelLen:28});
treemap(document.getElementById('tmPrograms'), D.q33_programs);
lollipop('cServices', D.q34_services, {color:NV, labelLen:32});
hbar('cInfo', D.q36_info, {color:TE, labelLen:26, max:65});
multiBar('cTech', D.q37_tech.tasks,
 [{label:'Confident',data:D.q37_tech['I am confident'],color:G},
  {label:'Need more practice',data:D.q37_tech['I need more practice'],color:GO},
  {label:'Not confident',data:D.q37_tech['I am not confident'],color:CR},
  {label:'N/A',data:D.q37_tech['N/A — I don\\'t do these'],color:SL}],
 {horizontal:true,stacked:true,labelLen:28});

// ---- Section 6
hbar('cExcl', D.q20_exclusion, {color:CR, labelLen:20, max:50});
multiBar('cSocial', D.q18_social.modes,
 [{label:'Every day',data:D.q18_social['Every day'],color:NV},
  {label:'Weekly',data:D.q18_social['Weekly'],color:TE},
  {label:'Monthly',data:D.q18_social['Monthly'],color:GO},
  {label:'A few times a year or never',data:D.q18_social['A few times a year or never'],color:SL}],
 {horizontal:true,stacked:true,labelLen:24});
donut('cNeighbor', [{label:'Yes',value:86,color:TE},{label:'No',value:14,color:CR}],
 {centerText:'86%',centerSub:'have someone',centerColor:'var(--teal)'});

document.querySelectorAll('.carousel').forEach(initCarousel);
observeFades();
window.addEventListener('resize',()=>{clearTimeout(window._rt);window._rt=setTimeout(()=>{
 treemap(document.getElementById('tmPrograms'), D.q33_programs);},250);});
"""

DASH_EXTRA_JS = r'''
// ===== Enhancement 1: Age-Cohort Filter Engine =====
const COHORT_DATA = {
  all: { note: "" },
  "60s": { importance: D.q2_importance["Age 60–69"], note: "Showing data for respondents age 60–69 where available. Some charts show all-ages data when an age breakdown is not available.", driving_vals:[85,11,4], walkSat_vals:[51,35,14] },
  "70s": { importance: D.q2_importance["Age 70–79"], note: "Showing data for respondents age 70–79 where available.", driving_vals:[72,22,6], walkSat_vals:[49,30,21] },
  "80plus": { importance: D.q2_importance["Age 80+"], note: "Showing data for respondents age 80+ where available.", driving_vals:[45,32,23], walkSat_vals:[36,40,24] }
};
let currentCohort = "all";
function applyCohortFilter(cohort) {
  currentCohort = cohort;
  document.querySelectorAll(".cohort-btn").forEach(function(b){ b.classList.toggle("active", b.dataset.cohort === cohort); });
  const note = document.getElementById("cohortNote");
  if (note) note.textContent = (COHORT_DATA[cohort] && COHORT_DATA[cohort].note) || "";
  if (cohort === "all") {
    multiBar("cImportance", D.q2_importance.levels,
      ["Age 60–69","Age 70–79","Age 80+"].map(function(k){ return {label:k, data:D.q2_importance[k], color:AGECOL[k]}; }),
      {horizontal:true, max:80, labelLen:20});
    multiBar("cDriving", D.q13_driving.groups,
      [{label:"Drives, no limitations",data:D.q13_driving["Drives, no limitations"],color:G},
       {label:"Drives with some limitations",data:D.q13_driving["Drives with some limitations"],color:GO},
       {label:"Does not drive",data:D.q13_driving["Does not drive"],color:CR}],
      {horizontal:true, stacked:true});
    multiBar("cWalk", D.q16_walk.groups,
      [{label:"Completely / Very satisfied",data:D.q16_walk["Completely / Very satisfied"],color:G},
       {label:"Somewhat satisfied",data:D.q16_walk["Somewhat satisfied"],color:GO},
       {label:"Slightly / Not at all",data:D.q16_walk["Slightly / Not at all satisfied"],color:CR}],
      {horizontal:true, stacked:true});
  } else {
    const cd = COHORT_DATA[cohort], dv = cd.driving_vals, wv = cd.walkSat_vals;
    const cohortLabel = cohort === "60s" ? "Age 60–69" : cohort === "70s" ? "Age 70–79" : "Age 80+";
    multiBar("cImportance", D.q2_importance.levels,
      [{label:cohortLabel, data:cd.importance, color:AGECOL[cohortLabel]}],
      {horizontal:true, max:80, labelLen:20});
    vbar("cDriving", [
      {label:"No limitations", value:dv[0], color:G},
      {label:"Some limitations", value:dv[1], color:GO},
      {label:"Does not drive", value:dv[2], color:CR}], {maxY:100});
    vbar("cWalk", [
      {label:"Completely/Very Satisfied", value:wv[0], color:G},
      {label:"Somewhat Satisfied", value:wv[1], color:GO},
      {label:"Slightly/Not Satisfied", value:wv[2], color:CR}], {maxY:60});
  }
  document.querySelectorAll(".cohort-filterable").forEach(function(el){
    const old = el.querySelector(".cohort-indicator"); if (old) old.remove();
    if (cohort !== "all") {
      const badge = document.createElement("div");
      badge.className = "cohort-indicator";
      badge.style.cssText = "display:inline-flex;align-items:center;gap:5px;background:var(--navy);color:#fff;font-size:11px;font-weight:700;padding:4px 10px;border-radius:8px;margin-top:8px;";
      badge.textContent = "🔍 Filtered: " + (cohort === "60s" ? "Age 60–69" : cohort === "70s" ? "Age 70–79" : "Age 80+");
      el.appendChild(badge);
    }
  });

  // ===== Enhancement 3: cohort vs all-ages diff badges =====
  const COHORT_VALS = {
    all:    { importance_very:58, driving_nolimit:71, driving_nondrive:9,  walk_satisfied:47, walk_unsatisfied:19, impairment:13, caregiving:41, bsc_part:49 },
    "60s":  { importance_very:47, driving_nolimit:85, driving_nondrive:4,  walk_satisfied:51, walk_unsatisfied:14, impairment:7,  caregiving:49, bsc_part:32 },
    "70s":  { importance_very:62, driving_nolimit:72, driving_nondrive:6,  walk_satisfied:49, walk_unsatisfied:21, impairment:9,  caregiving:40, bsc_part:56 },
    "80plus":{ importance_very:70, driving_nolimit:45, driving_nondrive:23, walk_satisfied:36, walk_unsatisfied:24, impairment:31, caregiving:31, bsc_part:60 }
  };
  const cv = COHORT_VALS[cohort] || COHORT_VALS.all;
  const BASE = COHORT_VALS.all;
  function renderDiff(containerId, metricKey, label) {
    const el = document.getElementById(containerId);
    if (!el) return;
    el.querySelectorAll(".diff-badge").forEach(function(b){ b.remove(); });
    if (cohort === "all") return;
    const diff = cv[metricKey] - BASE[metricKey];
    if (Math.abs(diff) < 1) return;
    const badge = document.createElement("span");
    badge.className = "diff-badge " + (diff > 0 ? "up" : "down");
    badge.innerHTML = (diff > 0 ? "↑ +" : "↓ ") + Math.abs(Math.round(diff)) + "pts vs all ages";
    badge.title = label + ": " + cv[metricKey] + "% for this cohort vs " + BASE[metricKey] + "% all ages";
    el.appendChild(badge);
  }
  renderDiff("dh_importance", "importance_very",  "Very/Somewhat Important to Stay");
  renderDiff("dh_driving",    "driving_nondrive", "Does Not Drive");
  renderDiff("dh_walk",       "walk_unsatisfied", "Walkability Dissatisfied");
}

// ===== Enhancement 2: Animated Number Counters =====
function animateCounter(el, target, suffix, duration) {
  suffix = suffix || ""; duration = duration || 1200;
  const isDecimal = String(target).indexOf(".") >= 0;
  const start = performance.now();
  function step(now) {
    const p = Math.min((now - start) / duration, 1);
    const ease = 1 - Math.pow(1 - p, 3);
    const val = ease * target;
    el.textContent = (isDecimal ? val.toFixed(1) : Math.round(val).toLocaleString()) + suffix;
    if (p < 1) requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}
function initCounters() {
  const io = new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if (e.isIntersecting && !e.target.dataset.counted) {
        e.target.dataset.counted = "1";
        animateCounter(e.target, parseFloat(e.target.dataset.count), e.target.dataset.suffix || "");
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.3 });
  document.querySelectorAll("[data-count]").forEach(function(el){ io.observe(el); });
}

// ===== Enhancement 5: Copy This Finding =====
function initCopyBtns() {
  document.querySelectorAll(".insight").forEach(function(el){
    if (el.querySelector(".copy-btn")) return;
    const btn = document.createElement("button");
    btn.className = "copy-btn"; btn.textContent = "📋 Copy"; btn.title = "Copy this finding to clipboard";
    btn.addEventListener("click", function(){
      const text = el.textContent.replace("📋 Copy", "").replace("✓ Copied", "").trim() + " — Belmont COA Needs Assessment 2025";
      navigator.clipboard.writeText(text).then(function(){
        btn.textContent = "✓ Copied"; btn.classList.add("copied");
        setTimeout(function(){ btn.textContent = "📋 Copy"; btn.classList.remove("copied"); }, 2200);
      }).catch(function(){
        btn.textContent = "Copy failed";
        setTimeout(function(){ btn.textContent = "📋 Copy"; }, 2000);
      });
    });
    el.appendChild(btn);
  });
}

// ===== Enhancement 6: Section Summary Sticky Bar =====
const SECTION_META = {
  "Community Profile & Values": { finding: "89% say remaining in Belmont is very or somewhat important", count: "6 charts" },
  "Housing & Financial Security": { finding: "37% of older homeowners are housing cost-burdened", count: "5 charts" },
  "Transportation & Walkability": { finding: "Unsafe sidewalks are the #1 transportation barrier for every group", count: "6 charts" },
  "Health, Disability & Caregiving": { finding: "41% of respondents are or recently were a caregiver", count: "7 charts" },
  "The Beech Street Center — Engagement & Programs": { finding: "69% of non-participants don't know what the BSC offers", count: "7 charts" },
  "Inclusion & Social Connection": { finding: "50% of all respondents don't know who to contact for social services", count: "3 charts" },
  "Recommendations & Action Plan": { finding: "6 evidence-based priorities derived from 1,944 responses", count: "6 priorities" },
  "Evidence-Based Recommendations": { finding: "6 evidence-based priorities derived from 1,944 responses", count: "6 priorities" }
};
function initSectionSummaryBar() {
  const ssbSection = document.getElementById("ssbSection");
  const ssbFinding = document.getElementById("ssbFinding");
  const ssbCount = document.getElementById("ssbCount");
  if (!ssbSection) return;
  const io = new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if (e.isIntersecting) {
        const h2 = e.target.querySelector("h2");
        if (h2) {
          const name = h2.textContent.trim();
          const meta = SECTION_META[name];
          if (meta) { ssbSection.textContent = name; ssbFinding.textContent = meta.finding; ssbCount.textContent = meta.count; }
        }
      }
    });
  }, { rootMargin: "-60px 0px -70% 0px", threshold: 0 });
  document.querySelectorAll(".seclabel").forEach(function(s){ io.observe(s); });
}

// ===== Enhancement 1: Snapshot Report Generator =====
window.generateSnapshot = function() {
  let overlay = document.getElementById('snapshotOverlay');
  if (!overlay) {
    overlay = document.createElement('div');
    overlay.className = 'snapshot-overlay';
    overlay.id = 'snapshotOverlay';
    overlay.innerHTML = `
      <div class="snapshot-box">
        <div class="snapshot-head">
          <h2>📄 Belmont COA — Finding Snapshot</h2>
          <button class="snapshot-close" onclick="document.getElementById('snapshotOverlay').classList.remove('open')">✕ Close</button>
        </div>
        <div class="snapshot-body">
          <div class="snap-title">Belmont Older Residents Needs Assessment</div>
          <div class="snap-sub">Town of Belmont · Council on Aging · October 2025 · N=1,944 respondents</div>
          <div class="snap-kpis">
            <div class="snap-kpi" style="background:var(--crimson-light);">
              <div class="sk-n" style="color:var(--crimson);">55%</div>
              <div class="sk-l" style="color:#7c1d15;">Couldn't afford home maintenance</div>
            </div>
            <div class="snap-kpi" style="background:var(--gold-light);">
              <div class="sk-n" style="color:#a16207;">69%</div>
              <div class="sk-l" style="color:#7a560f;">Non-participants unaware of BSC offerings</div>
            </div>
            <div class="snap-kpi" style="background:var(--purple-light);">
              <div class="sk-n" style="color:var(--purple);">41%</div>
              <div class="sk-l" style="color:#4c357f;">Currently or recently caregiving</div>
            </div>
            <div class="snap-kpi" style="background:var(--teal-light);">
              <div class="sk-n" style="color:var(--teal);">89%</div>
              <div class="sk-l" style="color:#10597a;">Want to remain in Belmont</div>
            </div>
            <div class="snap-kpi" style="background:var(--green-light);">
              <div class="sk-n" style="color:var(--green);">52%</div>
              <div class="sk-l" style="color:#1c5738;">Want guest speakers & lectures</div>
            </div>
            <div class="snap-kpi" style="background:#edf2f9;">
              <div class="sk-n" style="color:var(--navy);">7,250</div>
              <div class="sk-l" style="color:var(--slate);">Projected older residents by 2035</div>
            </div>
          </div>
          <div style="font-family:var(--serif);font-size:16px;font-weight:800;color:var(--navy);margin-bottom:10px;">🔍 Top Findings</div>
          <div class="snap-findings">
            <div class="snap-finding" style="background:var(--crimson-light);color:#7c1d15;border-left:4px solid var(--crimson);">⚠ <b>37% of older homeowners</b> spend more than 30% of their income on housing costs — and 28% who need home repairs cannot afford them.</div>
            <div class="snap-finding" style="background:var(--teal-light);color:#10597a;border-left:4px solid var(--teal);">🚶 <b>Lack of maintained sidewalks</b> is the #1 transportation barrier for every driving group — affecting 52% of non-drivers, 43% of limited drivers, and 30% of unrestricted drivers.</div>
            <div class="snap-finding" style="background:var(--gold-light);color:#7a560f;border-left:4px solid var(--gold);">📢 <b>42% of non-participants</b> at the Beech Street Center would participate if they had more knowledge about what's offered — the single most actionable engagement lever.</div>
            <div class="snap-finding" style="background:var(--purple-light);color:#4c357f;border-left:4px solid var(--purple);">🤝 Among caregivers who found caregiving challenging, <b>50% reported their social life deteriorated</b>, 39% experienced worsening mental health, and 32% worsening physical health.</div>
            <div class="snap-finding" style="background:#edf2f9;color:var(--navy);border-left:4px solid var(--navy);">📣 <b>50% of all respondents</b> don't know who to contact for social services — rising to 57% among those in their 60s. Awareness infrastructure is critically underdeveloped.</div>
          </div>
          <div style="font-family:var(--serif);font-size:16px;font-weight:800;color:var(--navy);margin-bottom:10px;">📋 Six Priority Recommendations</div>
          <div class="snap-recs">
            <div class="snap-rec" style="background:var(--crimson-light);border-color:var(--crimson);"><h4>🏠 Housing Stability</h4><p>Expand property tax relief beyond $2,000 cap; connect residents with home repair providers; increase ADU education.</p></div>
            <div class="snap-rec" style="background:var(--crimson-light);border-color:var(--crimson);"><h4>🚶 Walkable Streets</h4><p>Prioritize sidewalk repair in high-senior-density areas; expand BelderBus and volunteer driver programs.</p></div>
            <div class="snap-rec" style="background:var(--gold-light);border-color:var(--gold);"><h4>📋 BSC Programming</h4><p>Add evening/weekend hours; launch awareness campaign; lifelong learning series and wellness programming.</p></div>
            <div class="snap-rec" style="background:var(--gold-light);border-color:var(--gold);"><h4>🤝 Caregiver Support</h4><p>Monthly memory café; lifespan behavioral health programming; dementia-friendly designation.</p></div>
            <div class="snap-rec" style="background:var(--gold-light);border-color:var(--gold);"><h4>📣 Civic Inclusion</h4><p>Reframing Aging language; Senior Civic Academy; "no wrong door" policy; postcard outreach at age 75.</p></div>
            <div class="snap-rec" style="background:var(--teal-light);border-color:var(--teal);"><h4>🌐 Age-Friendly Belmont</h4><p>Integrate age-friendly principles across all town departments and boards by 2035.</p></div>
          </div>
          <div class="snap-footer">
            Belmont COA Needs Assessment 2025 · Research by UMass Boston Gerontology Institute · www.beechstreetcenter.org
          </div>
          <button class="snap-print-btn" onclick="printSnapshot()">🖨 Print This Summary</button>
        </div>
      </div>`;
    document.body.appendChild(overlay);
    overlay.addEventListener('click', function(e){ if (e.target === overlay) overlay.classList.remove('open'); });
  }
  overlay.classList.add('open');
};

window.printSnapshot = function() {
  const body = document.getElementById('snapshotOverlay').querySelector('.snapshot-body').innerHTML;
  const win = window.open('', '_blank');
  win.document.write(`<!DOCTYPE html><html><head><meta charset="utf-8"><title>Belmont COA Snapshot</title>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>*{box-sizing:border-box;margin:0;padding:0}body{font-family:'Inter',sans-serif;padding:28px;color:#1e293b;font-size:14px}
    .snap-title{font-family:'Playfair Display',serif;font-size:26px;font-weight:800;color:#1a3a6b;margin-bottom:4px}
    .snap-sub{font-size:12px;color:#64748b;margin-bottom:18px}
    .snap-kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:18px}
    .snap-kpi{border-radius:10px;padding:13px;text-align:center}
    .sk-n{font-family:'Playfair Display',serif;font-size:28px;font-weight:800;line-height:1}
    .sk-l{font-size:11px;font-weight:600;margin-top:4px}
    .snap-findings{display:flex;flex-direction:column;gap:8px;margin-bottom:18px}
    .snap-finding{border-radius:10px;padding:11px 14px;font-size:12.5px;line-height:1.5}
    .snap-recs{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-bottom:18px}
    .snap-rec{border-radius:10px;padding:12px;border-left:4px solid}
    .snap-rec h4{font-family:'Playfair Display',serif;font-size:13px;font-weight:800;color:#1a3a6b;margin-bottom:4px}
    .snap-rec p{font-size:11.5px;color:#3a4757;line-height:1.4}
    .snap-footer{border-top:1px solid #dde5ef;padding-top:12px;font-size:10px;color:#64748b;text-align:center}
    .snap-print-btn{display:none}
    @media print{button{display:none}}</style></head><body>${body}</body></html>`);
  win.document.close();
  win.focus();
  setTimeout(function(){ win.print(); }, 500);
};

// ===== Universal: high-contrast toggle + render date =====
window.hcMode = false;
window.toggleHC = function(){ window.hcMode = !window.hcMode; document.body.classList.toggle("hc", window.hcMode); };

document.querySelectorAll(".cohort-btn").forEach(function(b){ b.addEventListener("click", function(){ applyCohortFilter(b.dataset.cohort); }); });
initCounters();
initCopyBtns();
initSectionSummaryBar();
(function(){ const gd = document.getElementById("genDate"); if (gd) gd.textContent = "Rendered " + new Date().toLocaleDateString("en-US", {month:"long", day:"numeric", year:"numeric"}); })();
'''

def main():
    init = INIT.replace("__DATA__", json.dumps(D, ensure_ascii=False))
    html = (
        "<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\">"
        "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
        "<title>Belmont COA — Executive Dashboard</title>" + C.FONTS +
        "<style>" + A.CSS + DASH_CSS + "</style></head><body>" + BODY +
        "<script>" + C.chartjs() + "</script>" +
        "<script>" + A.HELPERS_JS + "</script>" +
        "<script>window.addEventListener('load',function(){" + init + DASH_EXTRA_JS + "});</script>" +
        "</body></html>"
    )
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", OUT, round(len(html)/1024), "KB")

if __name__ == "__main__":
    main()
