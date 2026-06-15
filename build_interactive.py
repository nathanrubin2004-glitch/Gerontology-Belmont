# -*- coding: utf-8 -*-
import json, os, html as _h
import belmont_common as C
import belmont_assets as A

D = C.DATA
OUT = os.path.join(C.HERE, "Outputs", "belmont_interactive.html")

# ---- extra appendix data only needed by the interactive tables -------------
EXTRA = {
  "q8_tenure": [{"label": "Own", "value": 86, "color": "var(--teal)"},
                {"label": "Rent", "value": 12, "color": "var(--gold)"},
                {"label": "Other", "value": 2, "color": "var(--slate)"}],
  "q22_help": [{"label": "Has an impairment", "value": 15, "color": "var(--crimson)"},
               {"label": "Does not have an impairment", "value": 4, "color": "var(--teal)"},
               {"label": "Lives alone", "value": 7, "color": "var(--gold)"},
               {"label": "Does not live alone", "value": 4, "color": "var(--slate)"}],
  "q26_difficulty": {  # Fig 32, by age
    "groups": ["Age 60–69", "Age 70–79", "Age 80+"],
    "Very / somewhat easy": [19, 23, 27],
    "Neither easy nor challenging": [15, 22, 16],
    "Very / somewhat challenging": [66, 55, 57]},
  "q35_other": [{"label": "Yes — visit other COAs", "value": 10, "color": "var(--teal)"},
                {"label": "No", "value": 90, "color": "var(--slate)"}],
}

# ---------------------------------------------------------------------------
# Table renderers
# ---------------------------------------------------------------------------
def _bar(v):
    hot = " hot" if v >= 20 else ""
    return (f'<div class="tb-cell"><div class="tb-track"><div class="tb-fill{hot}" '
            f'style="width:{min(v,100)}%"></div></div><span>{v}%</span></div>')

def table_cat(items):
    rows = "".join(
        f'<tr class="{"hi" if d["value"]>=20 else ""}"><td>{_h.escape(d["label"])}</td>'
        f'<td class="num">{_bar(d["value"])}</td></tr>' for d in items)
    return ('<table class="dt"><thead><tr><th>Response</th><th>Share</th></tr></thead>'
            f'<tbody>{rows}</tbody></table>')

def table_age(headers, rows):
    """headers: list of column names (e.g. ages). rows: list of (label,[vals])."""
    th = "".join(f"<th>{h}</th>" for h in headers)
    body = []
    for lbl, vals in rows:
        hi = "hi" if any(v >= 20 for v in vals) else ""
        tds = "".join(f'<td class="num">{_bar(v)}</td>' for v in vals)
        body.append(f'<tr class="{hi}"><td>{_h.escape(lbl)}</td>{tds}</tr>')
    return ('<table class="dt"><thead><tr><th>Response</th>' + th + '</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table>')

# ---------------------------------------------------------------------------
# Question registry
# ---------------------------------------------------------------------------
charts = []  # JS init lines

def add_chart(line): charts.append(line)

def qsec(qid, qnum, qtext, src, n, chart_html, table_html, insight=None, xref=None, extra=""):
    badges = f'<span class="badge {src[0]}">{src[1]}</span>'
    if n: badges += f'<span class="badge n">N = {n}</span>'
    ins = f'<div class="insight {insight[0]}">{insight[1]}</div>' if insight else ""
    xr = f'<div class="xref">🔗 {xref}</div>' if xref else ""
    return (f'<section class="qsec" id="sec-{qid}" data-search="{_h.escape(qtext.lower())}">'
            f'<div class="q-head"><span class="qnum">{qnum}</span>'
            f'<div><h3>{_h.escape(qtext)}</h3><div class="q-badges">{badges}</div></div>'
            f'<span class="qsec-toggle"></span></div>'
            f'{chart_html}{ins}{xr}{extra}'
            f'<details class="dt-wrap"><summary>Full data table</summary>{table_html}</details>'
            f'</section>')

def cbox(cid, h=320, container="canvas"):
    if container == "canvas":
        return f'<div class="chart-box" style="height:{h}px"><canvas id="{cid}"></canvas></div>'
    if container == "treemap":
        return (f'<div class="treemap" id="{cid}" style="height:{h}px"></div>'
                '<div class="tm-legend"><span><i style="background:var(--teal)"></i>Fitness</span>'
                '<span><i style="background:var(--navy)"></i>Education</span>'
                '<span><i style="background:var(--gold)"></i>Social</span>'
                '<span><i style="background:var(--purple)"></i>Wellness</span>'
                '<span><i style="background:var(--green)"></i>Arts</span></div>')
    return f'<div class="wordcloud" id="{cid}" style="min-height:{h}px"></div>'

def quote_carousel(cid, quotes, cite):
    slides = "".join(
        f'<div class="qc-slide{" active" if i==0 else ""}"><p>“{_h.escape(q)}”<cite>— {cite}</cite></p></div>'
        for i, q in enumerate(quotes))
    dots = "".join(f'<button class="qc-dot{" active" if i==0 else ""}"></button>' for i in range(len(quotes)))
    return (f'<div class="carousel" id="{cid}"><button class="qc-nav qc-prev">‹</button>'
            f'<button class="qc-nav qc-next">›</button>{slides}'
            f'<div class="qc-foot"><div class="qc-dots">{dots}</div><span class="qc-counter"></span></div></div>')

def related_links(items, scheme="teal"):
    """items: list of (target_id, label). Native smooth-scroll anchors (html{scroll-behavior:smooth})."""
    bg = "var(--green-light)" if scheme == "green" else "var(--teal-light)"
    col = "var(--green)" if scheme == "green" else "var(--teal)"
    links = "".join(
        f'<a href="#{tid}" style="font-size:11.5px;font-weight:600;color:{col};background:{bg};'
        f'padding:3px 9px;border-radius:8px;text-decoration:none;">{lbl}</a>'
        for tid, lbl in items)
    return ('<div class="crossref-tag" style="margin-top:10px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;">'
            '<span style="font-size:11px;font-weight:700;color:var(--slate);">🔗 Related:</span>' + links + '</div>')

SECTIONS = []  # (group_id, group_label, icon, [question_html...]) ; nav built from this
def group(gid, label, icon, items): SECTIONS.append((gid, label, icon, items))

# ===== GROUP 1: Community & Values =========================================
g1 = []
add_chart("multiBar('iQ2', D.q2_importance.levels, ['Age 60–69','Age 70–79','Age 80+'].map(k=>({label:k,data:D.q2_importance[k],color:AGECOL[k]})), {horizontal:true,max:80,labelLen:22});")
g1.append(qsec("iQ2", "Q2", "How important is it to you to remain living in Belmont as you get older?",
  ("survey","Survey"), "1,944", cbox("iQ2",360),
  table_age(["60–69","70–79","80+","All"], [
    ("Very Important",[47,62,70,58]),("Somewhat Important",[38,29,22,31]),
    ("Slightly Important",[9,6,5,7]),("Not at All Important",[6,3,3,4])]),
  ("gold","💛 <b>89%</b> of all respondents say remaining in Belmont is very or somewhat important — rising to <b>92%</b> among those 80+."),
  "Cross-reference: importance of staying rises with age even as housing and mobility barriers grow (see Q11, Q13)."))

add_chart("donut('iQ1', D.q1_residence, {legend:'right'});")
g1.append(qsec("iQ1", "Q1", "How long have you lived in Belmont?",
  ("survey","Survey"), "1,944", cbox("iQ1",300),
  table_cat(D["q1_residence"]),
  ("teal","🏘 <b>51%</b> of respondents have lived in Belmont 35 years or more; 75% for 15+ years.")))

add_chart("multiBar('iQ5', D.q5_officials.groups, [{label:'Agree',data:D.q5_officials['Strongly agree / Agree'],color:'var(--green)'},{label:'Neither',data:D.q5_officials['Neither agree nor disagree'],color:'var(--slate)'},{label:'Disagree',data:D.q5_officials['Disagree / Strongly disagree'],color:'var(--crimson)'}], {horizontal:true,stacked:true});")
g1.append(qsec("iQ5", "Q5", "“Local town officials consider the interests and concerns of older residents.”",
  ("survey","Survey"), "1,944", cbox("iQ5",320),
  table_age(["<15 yr","15–24","25–34","35–44","45+"], [
    ("Strongly agree / Agree",[37,36,41,35,23]),("Neither",[42,41,35,35,34]),
    ("Disagree / Strongly disagree",[21,24,25,31,43])]),
  ("warn","⚠ Overall, 31% disagree that officials consider older residents — but among 45+ year residents, <b>43%</b> disagree, the highest of any group."),
  "Cross-reference: distrust pairs with the 50% who don't know whom to contact (Q6) and feelings of exclusion (Q20)."))

add_chart("donut('iQ6', [{label:'Yes',value:50,color:'var(--teal)'},{label:'No',value:50,color:'var(--crimson)'}], {centerText:'50%',centerSub:\"don't know\",centerColor:'var(--crimson)'});")
g1.append(qsec("iQ6", "Q6", "Would you know whom to contact in Belmont for help accessing social services?",
  ("survey","Survey"), "1,944", cbox("iQ6",280),
  table_age(["60–69","70–79","80+","All"], [("Yes",[43,54,55,50]),("No",[57,46,45,50])]),
  ("warn","⚠ <b>50%</b> of all respondents don't know whom to contact — rising to <b>57%</b> of those in their 60s.")))

g1.append('<section class="qsec" id="iV" data-search="what do you value most about living in belmont open ended"><div class="q-head"><span class="qnum">Q4</span><div><h3>What do you value most about living in Belmont?</h3><div class="q-badges"><span class="badge survey">Open-ended · Table 4</span></div></div><span class="qsec-toggle"></span></div>'
  + quote_carousel("carValue", C.QUOTES_VALUE, "Belmont resident, 2025 COA Survey") + '</section>')
g1.append('<section class="qsec" id="iC" data-search="greatest concerns aging in place open ended"><div class="q-head"><span class="qnum">Q5b</span><div><h3>What are your greatest concerns about continuing to live in Belmont as you get older?</h3><div class="q-badges"><span class="badge survey">Open-ended · Table 5</span></div></div><span class="qsec-toggle"></span></div>'
  + '<div class="insight warn">⚠ Written concerns clustered on three themes: property taxes &amp; cost of living, difficulty maintaining homes &amp; limited housing options, and threats to wellness &amp; independence.</div>'
  + quote_carousel("carConcern", C.QUOTES_CONCERN, "Belmont resident, 2025 COA Survey")
  + '<div class="crossref">🔗 <b>Cross-Reference:</b> Transportation barriers appear across multiple questions — '
    'Q14 (unsafe sidewalks, the #1 barrier), Q16 (walkability dissatisfaction rising with age to 24%), and '
    'Q15 (18% of non-drivers missed medical appointments). Together these paint a picture of a mobility crisis '
    'for Belmont\'s oldest residents.</div>' + '</section>')
group("community", "Community & Values", "🏛", g1)

# ===== GROUP 2: Housing & Finances =========================================
g2 = []
add_chart("donut('iQ8', D.EXTRA.q8_tenure, {legend:'right'});")
g2.append(qsec("iQ8","Q8","Do you own or rent your current residence?",("survey","Survey"),"1,944",
  cbox("iQ8",280), table_age(["60–69","70–79","80+","All"],[("Own",[87,87,84,86]),("Rent",[11,11,13,12]),("Other",[2,2,3,2])]),
  ("teal","🏠 <b>86%</b> of respondents own their home; ownership is high across every age group.")))

add_chart("donut('iQ9', D.q9_modifications, {});")
g2.append(qsec("iQ9","Q9","Does your residence need home modifications to live safely for the next 5 years?",("survey","Survey"),"1,944",
  cbox("iQ9",300), table_cat([{"label":x["label"],"value":x["value"]} for x in D["q9_modifications"]]),
  ("warn","⚠ Almost half need modifications — and of those, <b>18%</b> cannot afford them.")))

add_chart("donut('iQ10', D.q10_repairs, {});")
g2.append(qsec("iQ10","Q10","Does your residence need home repairs to live safely for the next 5 years?",("survey","Survey"),"1,944",
  cbox("iQ10",300), table_cat([{"label":x["label"],"value":x["value"]} for x in D["q10_repairs"]]),
  ("warn","⚠ Of those who need repairs, <b>28%</b> cannot afford them — double the rate for modifications.")))

add_chart("multiBar('iQ11', D.q11_housing.types, ['Age 60–69','Age 70–79','Age 80+'].map(k=>({label:k,data:D.q11_housing[k],color:AGECOL[k]})), {horizontal:true,max:55,labelLen:28});")
g2.append(qsec("iQ11","Q11","If you needed to move in the next 5 years, what housing would you prefer?",("survey","Survey"),"1,944",
  cbox("iQ11",420), table_age(["60–69","70–79","80+","All"],[
    ("Smaller single-family home",[50,32,16,35]),("Apartment / condo / townhome",[42,35,21,34]),
    ("Senior independent living",[24,29,29,26]),("Assisted living / CCRC",[7,19,30,17]),
    ("ADU",[9,10,7,9]),("Multigenerational home",[9,9,9,9]),("Multi-family home",[11,8,4,8]),
    ("Affordable housing",[7,7,10,8]),("Cohousing",[7,4,2,4])]),
  ("teal","🏡 Preferences shift sharply with age: 80+ favor assisted living/CCRC (30%) and senior independent living (29%); 60s favor a smaller single-family home (50%)."),
  "Cross-reference: 86% own today (Q8) yet many want to downsize — focus groups noted a lack of affordable, accessible options in Belmont."))

add_chart("hbar('iQ41', D.q41_hardship, {color:'var(--crimson)',labelLen:28,max:60});")
g2.append(qsec("iQ41","Q41","In the past 12 months, was there a time you did not have money for necessities?",("survey","Survey"),"372",
  cbox("iQ41",360), table_cat(D["q41_hardship"]),
  ("warn","⚠ 81% did not lack money. Among the 19% (n=372) who did, home-related costs dominate: home maintenance (55%) and real estate taxes (35%).")))
group("housing", "Housing & Finances", "🏠", g2)

# ===== GROUP 2b: Employment & Finance ======================================
ge = []
add_chart("multiBar('iQ38', D.q38_employment.groups, [{label:'Full-time',data:D.q38_employment['Full-time'],color:'var(--teal)'},{label:'Part-time',data:D.q38_employment['Part-time'],color:'var(--gold)'},{label:'Retired',data:D.q38_employment['Retired'],color:'var(--navy)'}], {horizontal:false,maxY:100});")
ge.append(qsec("iQ38","Q38","What is your current employment status?",("survey","Survey"),"1,944",
  cbox("iQ38",300), table_age(["60–69","70–79","80+"],[
    ("Full-time",[41,11,3]),("Part-time",[22,17,6]),("Retired",[32,72,91])]),
  ("teal","💼 <b>41%</b> of respondents in their 60s still work full-time — a key reason why evening and weekend programming at the BSC matters.")))
group("employment", "Employment & Finance", "💼", ge)

# ===== GROUP 3: Transportation & Walkability ===============================
g3 = []
add_chart("hbar('iQ12', D.q12_modes, {color:'var(--teal)',labelLen:24,max:95});")
g3.append(qsec("iQ12","Q12","What are the primary ways you meet your transportation needs?",("survey","Survey"),"1,944",
  cbox("iQ12",340), table_cat(D["q12_modes"]),
  ("teal","🚗 <b>85%</b> drive themselves and <b>59%</b> walk; 35% use MBTA buses. Reliance on a partner/child rises to 32% among those 80+.")))

add_chart("multiBar('iQ13', D.q13_driving.groups, [{label:'Drives, no limitations',data:D.q13_driving['Drives, no limitations'],color:'var(--green)'},{label:'Drives with some limitations',data:D.q13_driving['Drives with some limitations'],color:'var(--gold)'},{label:'Does not drive',data:D.q13_driving['Does not drive'],color:'var(--crimson)'}], {horizontal:true,stacked:true});")
g3.append(qsec("iQ13","Q13","Which best describes your driving status?",("survey","Survey"),"1,944",
  cbox("iQ13",300), table_age(["60–69","70–79","80+","All"],[
    ("Drives, no limitations",[85,72,45,71]),("Drives with some limitations",[11,22,32,20]),("Does not drive",[4,6,23,9])]),
  ("gold","🚦 <b>55%</b> of respondents 80+ modify their driving or don't drive at all; nearly a quarter of 80+ don't drive.")))

add_chart("multiBar('iQ14', D.q14_difficulties.barriers, [{label:'Does not drive',data:D.q14_difficulties['Does not drive'],color:'var(--crimson)'},{label:'Drives w/ limits',data:D.q14_difficulties['Drives w/ limits'],color:'var(--gold)'},{label:'Drives, no limits',data:D.q14_difficulties['Drives, no limits'],color:'var(--teal)'}], {horizontal:true,max:60,labelLen:30});")
g3.append(qsec("iQ14","Q14","What difficulties do you have getting the transportation you need?",("survey","Survey"),"725",
  cbox("iQ14",380), table_age(["No drive","Limited","Drivers"],[
    ("Lack of maintained sidewalks",[52,43,30]),("Public transit unavailable / inconvenient",[24,34,30]),
    ("Physical limitations",[29,16,4]),("Transport not available where needed",[22,20,12]),
    ("No one to depend on for a ride",[20,11,5]),("Cost too much",[14,12,7])]),
  ("teal","🚶 <b>Lack of maintained sidewalks</b> is the top barrier across every driving group — cited by 52% of non-drivers, 43% of limited drivers, and 30% of unrestricted drivers."),
  "Cross-reference: sidewalk safety also depresses walkability satisfaction (Q16) and is the most-quoted infrastructure concern in Tables 5 & 6.",
  extra=related_links([("sec-iQ16","Q16 Walkability →"),("sec-iQ15","Q15 Missed Appointments →"),("sec-iQ21","Q21 Disability →")])))

add_chart("vbar('iQ15', D.q15_missed.groups.map((g,i)=>({label:g,value:D.q15_missed.values[i],color:['var(--teal)','var(--gold)','var(--crimson)'][i]})), {maxY:24});")
g3.append(qsec("iQ15","Q15","Did you have to miss, cancel, or reschedule a medical appointment for lack of transportation?",("survey","Survey"),"1,944",
  cbox("iQ15",280), table_cat([{"label":g,"value":D["q15_missed"]["values"][i]} for i,g in enumerate(D["q15_missed"]["groups"])]),
  ("warn","⚠ Only 4% overall — but <b>18%</b> of non-drivers and 8% of limited drivers have missed a medical appointment.")))

add_chart("multiBar('iQ16', D.q16_walk.groups, [{label:'Completely / Very satisfied',data:D.q16_walk['Completely / Very satisfied'],color:'var(--green)'},{label:'Somewhat satisfied',data:D.q16_walk['Somewhat satisfied'],color:'var(--gold)'},{label:'Slightly / Not at all',data:D.q16_walk['Slightly / Not at all satisfied'],color:'var(--crimson)'}], {horizontal:true,stacked:true});")
g3.append(qsec("iQ16","Q16","How satisfied are you with the walkability of Belmont?",("survey","Survey"),"1,944",
  cbox("iQ16",300), table_age(["60–69","70–79","80+","All"],[
    ("Completely / Very satisfied",[51,49,36,47]),("Somewhat satisfied",[35,30,40,34]),("Slightly / Not at all",[14,21,24,19])]),
  ("warn","⚠ Dissatisfaction rises steadily with age: 14% (60s) → 20% (70s) → 24% (80+)."),
  extra='<div class="crossref">🔗 <b>Cross-Reference:</b> Physical limitations (16% of Q14 respondents with '
        'transport difficulties) connect directly to Q21, where 31% of respondents age 80+ report a limiting '
        'impairment. Safe sidewalks and accessible transit are health infrastructure.</div>'
        + related_links([("sec-iQ14","Q14 Transport Barriers →"),("sec-iQ21","Q21 Disability →")])))

add_chart("hbar('iQ17', D.q17_walk_reasons, {color:'var(--green)',labelLen:28,max:90});")
g3.append(qsec("iQ17","Q17","What are the reasons that you walk in Belmont?",("survey","Survey"),"1,944",
  cbox("iQ17",340), table_cat(D["q17_walk_reasons"]),
  ("green","🚶 <b>Exercise (83%)</b> leads, followed by reaching local businesses (49%) and errands (48%) — walkability is woven into daily life.")))
group("transport", "Transportation & Walkability", "🚍", g3)

# ===== GROUP 4: Social Connection ==========================================
g4 = []
add_chart("multiBar('iQ18', D.q18_social.modes, [{label:'Every day',data:D.q18_social['Every day'],color:'var(--navy)'},{label:'Weekly',data:D.q18_social['Weekly'],color:'var(--teal)'},{label:'Monthly',data:D.q18_social['Monthly'],color:'var(--gold)'},{label:'A few times a year or never',data:D.q18_social['A few times a year or never'],color:'var(--slate)'}], {horizontal:true,stacked:true,labelLen:26});")
g4.append(qsec("iQ18","Q18","How often do you connect with family, friends, or neighbors?",("survey","Survey"),"1,944",
  cbox("iQ18",300), table_age(["In person","Phone/Zoom","Email/social"],[
    ("Every day",[24,44,60]),("Weekly",[45,38,25]),("Monthly",[25,14,9]),("A few times a year or never",[6,4,6])]),
  ("teal","📞 69% get together in person weekly; 85% use email/social media weekly. But 13% of those 80+ rarely or never use email/social media (vs 4% of 60s)."),
  "Cross-reference: the digital divide for 80+ (Q18, Q37) reinforces the value of print communication (Q36)."))

add_chart("donut('iQ19', [{label:'Yes',value:86,color:'var(--teal)'},{label:'No',value:14,color:'var(--crimson)'}], {centerText:'86%',centerSub:'have someone',centerColor:'var(--teal)'});")
g4.append(qsec("iQ19","Q19","Do you know someone living close by you can rely on for help?",("survey","Survey"),"1,944",
  cbox("iQ19",280), table_age(["60–69","70–79","80+","All"],[("Yes",[84,88,86,86]),("No",[16,12,14,14])]),
  ("warn","⚠ <b>14%</b> — nearly 1 in 7 — have no one nearby to depend on for help.")))

add_chart("hbar('iQ20', D.q20_exclusion, {color:'var(--crimson)',labelLen:22,max:50});")
g4.append(qsec("iQ20","Q20","In the past 5 years, have you felt excluded in Belmont?",("survey","Survey"),"447",
  cbox("iQ20",280), table_cat(D["q20_exclusion"]),
  ("warn","⚠ 23% felt excluded in the past 5 years. Among them, age (42%), income (28%), and political views (28%) were the most-cited reasons.")))
group("social", "Social Connection", "🤝", g4)

# ===== GROUP 5: Health & Caregiving ========================================
g5 = []
add_chart("vbar('iQ21', D.q21_impairment.map((d,i)=>({label:d.label,value:d.value,color:i===2?'var(--crimson)':'var(--purple)'})), {maxY:40});")
add_chart("donut('iQ21acs', D.acs_disability, {legend:'right',cutout:'58%'});")
g5.append(qsec("iQ21","Q21","Do you have an impairment that limits your ability to participate in your community?",("survey","Survey"),"1,944",
  cbox("iQ21",220) + '<div class="q-sub">Disability count among residents 65+ (ACS)</div>' + cbox("iQ21acs",200),
  table_age(["60–69","70–79","80+","All"],[("Yes — limiting impairment",[7,9,31,13]),("No",[93,91,69,87])]),
  ("purple","♿ Impairment climbs with age: 7% (60s) → 9% (70s) → <b>31%</b> (80+). ACS data show 25% of Belmont residents 65+ have at least one disability.")))

add_chart("vbar('iQ22', D.EXTRA.q22_help, {maxY:20});")
g5.append(qsec("iQ22","Q22","Do you have sufficient help to meet your needs?",("survey","Survey"),"1,944",
  cbox("iQ22",280), table_cat([{"label":x["label"]+" — lack enough help","value":x["value"]} for x in EXTRA["q22_help"]]),
  ("warn","⚠ <b>15%</b> of respondents with an impairment do not have enough help — more than 3× the rate of those without (4%). Living alone raises the gap (7%).")))

add_chart("donut('iQ23', [{label:'Yes — affected',value:25,color:'var(--crimson)'},{label:'No',value:75,color:'var(--slate)'}], {centerText:'25%',centerSub:'affected',centerColor:'var(--crimson)'});")
g5.append(qsec("iQ23","Q23","Have you, friends, or family been affected by substance misuse?",("survey","Survey"),"1,944",
  cbox("iQ23",280), table_age(["60–69","70–79","80+","All"],[("Yes",[32,26,13,25]),("No",[68,74,87,75])]),
  ("warn","⚠ <b>25%</b> have been affected by substance misuse — highest among those in their 60s (32%).")))

add_chart("vbar('iQ25', D.q25_caregiving.map(d=>({label:d.label,value:d.value,color:'var(--gold)'})), {maxY:60});")
g5.append(qsec("iQ25","Q25","Do you now, or did you in the past 5 years, provide care to a disabled or frail person?",("survey","Survey"),"1,944",
  cbox("iQ25",280), table_cat([{"label":d["label"],"value":d["value"]} for d in D["q25_caregiving"]]+[{"label":"All Ages","value":41}]),
  ("gold","🤝 <b>41%</b> of all respondents are or recently were caregivers — highest among those in their 60s (49%).")))

add_chart("multiBar('iQ26', D.EXTRA.q26_difficulty.groups, [{label:'Very / somewhat easy',data:D.EXTRA.q26_difficulty['Very / somewhat easy'],color:'var(--green)'},{label:'Neither',data:D.EXTRA.q26_difficulty['Neither easy nor challenging'],color:'var(--slate)'},{label:'Very / somewhat challenging',data:D.EXTRA.q26_difficulty['Very / somewhat challenging'],color:'var(--crimson)'}], {horizontal:true,stacked:true});")
g5.append(qsec("iQ26","Q26","How challenging was it to provide care and meet your other responsibilities?",("survey","Survey"),"caregivers",
  cbox("iQ26",280), table_age(["60–69","70–79","80+"],[
    ("Very / somewhat easy",[19,23,27]),("Neither",[15,22,16]),("Very / somewhat challenging",[66,55,57])]),
  ("warn","⚠ <b>57%</b> of all caregivers found it very or somewhat challenging — rising to 66% among caregivers in their 60s.")))

add_chart("multiBar('iQ27', D.q27_deterioration.areas, [{label:'Found caregiving challenging',data:D.q27_deterioration['Found caregiving challenging'],color:'var(--crimson)'},{label:'Found it easy / neutral',data:D.q27_deterioration['Found it easy / neutral'],color:'var(--slate)'}], {horizontal:true,max:60,labelLen:26});")
g5.append(qsec("iQ27","Q27","In your role as a caregiver, what have you experienced?",("survey","Survey"),"caregivers",
  cbox("iQ27",300), table_age(["Challenging","Easy/neutral"],[
    ("Social life deteriorated",[50,10]),("Mental health worsened",[39,6]),
    ("Physical health worsened",[32,8]),("Finances declined",[23,4])]),
  ("warn","⚠ <b>50%</b> of caregivers who found caregiving challenging reported their social life deteriorated — five times the rate of those who found it easy.")))

add_chart("wordcloud(document.getElementById('iQ28'), D.q28_conditions);")
g5.append(qsec("iQ28","Q28","Did the person you cared for have any of the following conditions?",("survey","Survey"),"caregivers",
  cbox("iQ28",260,"wordcloud"), table_cat(D["q28_conditions"]),
  ("purple","🧠 <b>Frailty/mobility impairment (60%)</b> is most common, followed by chronic disease (30%); 27% cared for someone with Alzheimer's or dementia.")))

add_chart("hbar('iQ29', D.q29_supports, {color:'var(--purple)',labelLen:26,max:45});")
g5.append(qsec("iQ29","Q29","What supports were, or would have been, most valuable to you as a caregiver?",("survey","Survey"),"caregivers",
  cbox("iQ29",320), table_cat(D["q29_supports"]),
  ("teal","🤲 Caregivers most value informal family/friend support (40%) and formal in-home care (39%) — a mix of clinical, social, and emotional help.")))
group("health", "Health & Caregiving", "🩺", g5)

# ===== GROUP 6: Beech Street Center ========================================
g6 = []
add_chart("vbar('iQ30', D.q30_participation.map(d=>({label:d.label,value:d.value,color:'var(--green)'})), {maxY:70});")
add_chart("donut('iQ30f', D.q30_frequency, {});")
g6.append(qsec("iQ30","Q30","How frequently do you use programs or services offered by the Beech Street Center?",("survey","Survey"),"1,944",
  cbox("iQ30",220) + '<div class="q-sub">Frequency among participants (excludes “never”)</div>' + cbox("iQ30f",260),
  table_age(["60–69","70–79","80+"],[("Have participated",[32,56,60])]) ,
  ("green","📈 Participation nearly doubles from the 60s (32%) to the 70s (56%) — the 60s are the largest untapped audience. Among participants, 48% attend only a few times a year.")))

add_chart("multiBar('iQ31', D.q31_barriers.barriers, [{label:'Regular use',data:D.q31_barriers['Regular use'],color:'var(--green)'},{label:'A few times a year',data:D.q31_barriers['A few times a year'],color:'var(--gold)'},{label:'Never',data:D.q31_barriers['Never'],color:'var(--crimson)'}], {horizontal:true,max:75,labelLen:28});")
g6.append(qsec("iQ31","Q31","Which factors limit how often you attend the Beech Street Center?",("survey","Survey"),"1,944",
  cbox("iQ31",400), table_age(["Regular","Few/yr","Never"],[
    ("Don't know what's offered",[9,20,69]),("Still working",[11,22,34]),
    ("Don't need the services",[23,30,31]),("Not interested in programs",[15,22,23]),
    ("Don't identify with people there",[6,15,14]),("Don't have time",[14,16,13]),
    ("Participate elsewhere",[10,15,6]),("Lack of parking",[17,10,3])]),
  ("warn","⚠ <b>69%</b> of non-participants don't know what the BSC offers — the single greatest engagement gap. Only 20% of infrequent participants say the same."),
  "Cross-reference: awareness, not interest, is the binding constraint — see facilitators (Q32) and preferred info sources (Q36).",
  extra='<div class="crossref">🔗 <b>Cross-Reference:</b> 69% of non-participants don\'t know what the BSC offers '
        '(Q31), while 33% would participate if programs were better suited to their needs (Q32). Combining '
        'awareness outreach with programming redesign could drive significantly higher engagement across both '
        'groups.</div>'
        + related_links([("sec-iQ32","Q32 What Would Help →"),("sec-iQ33","Q33 Program Priorities →")], "green")))

add_chart("multiBar('iQ32', D.q32_facilitators.facilitators, [{label:'Regular use',data:D.q32_facilitators['Regular use'],color:'var(--green)'},{label:'A few times a year',data:D.q32_facilitators['A few times a year'],color:'var(--gold)'},{label:'Never',data:D.q32_facilitators['Never'],color:'var(--crimson)'}], {horizontal:true,max:48,labelLen:28});")
g6.append(qsec("iQ32","Q32","“I would be more likely to use the Beech Street Center if…”",("survey","Survey"),"1,944",
  cbox("iQ32",380), table_age(["Regular","Few/yr","Never"],[
    ("More knowledge about programs",[15,35,42]),("Programs better suited to my needs",[27,33,24]),
    ("Programs offered at night",[28,22,14]),("Programs offered on weekends",[34,19,14]),
    ("More people like myself",[16,18,15]),("Included residents of all ages",[6,13,14]),
    ("Cost reduced or eliminated",[22,12,7]),("More remote programs",[11,10,8])]),
  ("green","✓ <b>42%</b> of non-participants would attend with more program knowledge; regular users most want evening (28%) and weekend (34%) options.")))

add_chart("treemap(document.getElementById('iQ33'), D.q33_programs);")
g6.append(qsec("iQ33","Q33","Which programs would you prioritize expanding through the Beech Street Center?",("survey","Survey"),"1,944",
  cbox("iQ33",380,"treemap"), table_cat(sorted([{"label":d["label"],"value":d["value"]} for d in D["q33_programs"]],key=lambda x:-x["value"])),
  ("teal","🎤 <b>Guest speakers / lectures (52%)</b> top the list, followed by indoor exercise (43%) and educational courses (40%).")))

add_chart("lollipop('iQ34', D.q34_services, {color:'var(--navy)',labelLen:34});")
g6.append(qsec("iQ34","Q34","Which services would you prioritize expanding through the Beech Street Center?",("survey","Survey"),"1,944",
  cbox("iQ34",320), table_cat(D["q34_services"]),
  ("navy","ℹ <b>Information &amp; referral on local resources (41%)</b> is the clear top service priority across regular, infrequent, and non-participants alike.")))

# Q45 — Resident Voices (richer panel: summary stat cards + comments carousel)
g6.append(
  '<section class="qsec fade-in" id="iBSCvoices" data-search="beech street center voices comments residents speak q45 additional thoughts">'
  '<div class="q-head"><span class="qnum">Q45</span>'
  '<div><h3>Resident Voices: Comments on the Beech Street Center</h3>'
  '<div class="q-badges"><span class="badge survey">Survey</span><span class="badge n">n = 829</span></div></div>'
  '<span class="qsec-toggle"></span></div>'
  '<div class="card-q">43% of respondents (829 people) provided open-ended comments about the Beech Street Center and the future needs of older residents in Belmont.</div>'
  '<div class="bsc-voice-stats">'
    '<div class="bvs a"><div class="bvs-n">~40%</div><div class="bvs-t">Had suggestions for improving programs and services</div></div>'
    '<div class="bvs b"><div class="bvs-n">~20%</div><div class="bvs-t">Wanted to keep the BSC exclusively for the COA</div></div>'
    '<div class="bvs c"><div class="bvs-n">Significant</div><div class="bvs-t">Felt older residents are not heard or respected by town decision-makers</div></div>'
  '</div>'
  '<h4 class="bsc-voices-h">In Their Own Words</h4>'
  + quote_carousel("carBSC", C.QUOTES_BSC, "Survey Respondent")
  + '<div class="insight green" style="margin-top:16px;">✓ The Beech Street Center is deeply valued — but residents want expanded hours, stronger outreach, and a culture of inclusion and transparency in decision-making.</div>'
  + '''<div style="margin-top:18px;">
  <h4 style="font-family:var(--serif);font-size:16px;color:var(--navy);margin-bottom:10px;">Theme Breakdown — Open-Ended Responses (n=829)</h4>
  <table style="width:100%;border-collapse:collapse;font-size:13px;">
    <thead>
      <tr style="background:var(--navy);color:#fff;">
        <th style="padding:10px 14px;text-align:left;font-weight:700;border-radius:10px 0 0 0;">Theme</th>
        <th style="padding:10px 14px;text-align:center;font-weight:700;">Est. Share</th>
        <th style="padding:10px 14px;text-align:center;font-weight:700;">Est. Count</th>
        <th style="padding:10px 14px;text-align:left;font-weight:700;border-radius:0 10px 0 0;">Key Implication</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background:#f8f9fc;">
        <td style="padding:10px 14px;font-weight:600;color:var(--green);">✅ Positive feedback for COA / BSC</td>
        <td style="padding:10px 14px;text-align:center;font-weight:700;">~25%</td>
        <td style="padding:10px 14px;text-align:center;color:var(--slate);">~207</td>
        <td style="padding:10px 14px;color:var(--slate);">Strong foundation of goodwill to build on</td>
      </tr>
      <tr>
        <td style="padding:10px 14px;font-weight:600;color:#a16207;">📋 Suggestions for programs/services</td>
        <td style="padding:10px 14px;text-align:center;font-weight:700;">~40%</td>
        <td style="padding:10px 14px;text-align:center;color:var(--slate);">~332</td>
        <td style="padding:10px 14px;color:var(--slate);">Largest theme — evening hours, variety, outreach</td>
      </tr>
      <tr style="background:#f8f9fc;">
        <td style="padding:10px 14px;font-weight:600;color:var(--teal);">🏛 Keep BSC exclusively for COA</td>
        <td style="padding:10px 14px;text-align:center;font-weight:700;">~20%</td>
        <td style="padding:10px 14px;text-align:center;color:var(--slate);">~166</td>
        <td style="padding:10px 14px;color:var(--slate);">Fear that space/identity is being diluted</td>
      </tr>
      <tr>
        <td style="padding:10px 14px;font-weight:600;color:var(--crimson);">📣 Older residents feel unheard by Town</td>
        <td style="padding:10px 14px;text-align:center;font-weight:700;">~15%</td>
        <td style="padding:10px 14px;text-align:center;color:var(--slate);">~124</td>
        <td style="padding:10px 14px;color:var(--slate);">Civic inclusion and dignity are essential</td>
      </tr>
      <tr style="background:#f8f9fc;">
        <td style="padding:10px 14px;font-weight:600;color:var(--slate);">💬 Other / miscellaneous</td>
        <td style="padding:10px 14px;text-align:center;font-weight:700;">~5%</td>
        <td style="padding:10px 14px;text-align:center;color:var(--slate);">~41</td>
        <td style="padding:10px 14px;color:var(--slate);">Varied individual concerns</td>
      </tr>
    </tbody>
  </table>
  <p style="font-size:11px;color:var(--slate);font-style:italic;margin-top:8px;">Theme shares are estimated from qualitative analysis of 829 open-ended responses. Percentages are approximate and non-mutually exclusive.</p>
</div>'''
  '</section>')

add_chart("donut('iQ35', D.EXTRA.q35_other, {centerText:'10%',centerSub:'visit others',centerColor:'var(--teal)'});")
g6.append(qsec("iQ35","Q35","Do you visit other Councils on Aging / senior centers?",("survey","Survey"),"1,944",
  cbox("iQ35",280), table_age(["60–69","70–79","80+","All"],[("Yes",[6,11,15,10]),("No",[94,89,85,90])]),
  ("teal","🚪 Only 10% visit other COAs — but that rises to 22% among those who attend the Beech Street Center regularly.")))

group("bsc", "Beech Street Center", "🏢", g6)

# ===== GROUP 7: Communication & Technology =================================
g7 = []
add_chart("hbar('iQ36', D.q36_info, {color:'var(--teal)',labelLen:26,max:65});")
g7.append(qsec("iQ36","Q36","Where do you prefer to find information about the Beech Street Center?",("survey","Survey"),"1,944",
  cbox("iQ36",340), table_cat(D["q36_info"]),
  ("gold","📰 The <b>Belmont Voice (59%)</b> and the print newsletter (44%) lead. Print is preferred by 60% of those 80+; digital sources skew younger."),
  "Cross-reference: print preference among 80+ aligns with the digital divide in Q18 and Q37 — multi-channel outreach is essential."))

add_chart("multiBar('iQ37', D.q37_tech.tasks, [{label:'Confident',data:D.q37_tech['I am confident'],color:'var(--green)'},{label:'Need more practice',data:D.q37_tech['I need more practice'],color:'var(--gold)'},{label:'Not confident',data:D.q37_tech['I am not confident'],color:'var(--crimson)'},{label:'N/A',data:D.q37_tech['N/A — I don\\'t do these'],color:'var(--slate)'}], {horizontal:true,stacked:true,labelLen:28});")
g7.append(qsec("iQ37","Q37","How confident do you feel about the following online activities?",("survey","Survey"),"1,944",
  cbox("iQ37",320), table_age(["Confident","Practice","Not conf.","N/A"],[
    ("Finding information online",[82,9,4,5]),("Submitting applications online",[75,10,7,8]),
    ("Purchasing & managing money online",[77,7,6,10]),("Staying safe online",[63,17,13,7]),
    ("Virtual medical appointments",[71,8,6,15]),("Registering for events online",[79,8,5,8])]),
  ("warn","⚠ <b>30%</b> of respondents are not confident or need more practice staying safe online — a clear opening for technology-skills programming.")))
group("tech", "Communication & Technology", "📡", g7)

# ===========================================================================
# Recommendations panel
# ===========================================================================
def rec_full_html():
    out = ['<div class="rec-banner"><h2>Evidence-Based Recommendations &amp; Action Plan</h2>'
           '<p>Six priorities derived from 1,944 survey responses, demographic analysis, key informant '
           'interviews, and resident focus groups.</p></div><div class="recgrid wide">']
    for ri, r in enumerate(C.RECS):
        crit = "crit" if r["priority"] == "Critical" else ""
        bars = "".join(
            f'<div class="evbar"><div class="ev-top"><span>{lbl}</span><b>{disp}</b></div>'
            f'<div class="ev-track"><div class="ev-fill" style="width:{min(width,100)}%"></div></div></div>'
            for lbl, width, disp in C.REC_BARS[ri])
        acts = "".join(f"<li>{a}</li>" for a in r["actions"])
        tags = "".join(f"<span>{t}</span>" for t in r["tags"])
        out.append(
            f'<div class="rec {crit}" style="border-left-color:{r["color"]}">'
            f'<div class="rec-head"><span class="ico">{r["icon"]}</span><h3>{r["title"]}</h3>'
            f'<span class="prio {r["priority"]}">{r["priority"]}</span></div>'
            f'<p class="sum">{r["summary"]}</p>'
            f'<div class="ev-title">Supporting evidence</div><div class="evbars">{bars}</div>'
            f'<div class="ev-title">Key actions</div><ul class="rec-actions">{acts}</ul>'
            f'<div class="rec-quote">“{r["quote"]}”</div>'
            f'<div class="rec-tags">{tags}</div></div>')
    out.append('</div>')
    # timeline
    phases = [
      ("Phase 1", "0–6 Months", "var(--crimson)", "var(--crimson-light)", ["Launch COA strategic-planning process",
        "Postcard outreach to residents at age 75", "BSC awareness campaign",
        "Property-tax relief review", "Draft a BSC mission statement"]),
      ("Phase 2", "6–18 Months", "var(--gold)", "var(--gold-light)", ["Launch evening & weekend programming",
        "Stand up a volunteer-driver program", "Publish a home-modification provider list",
        "Pilot the Senior Civic Academy", "Pursue Dementia Friendly designation"]),
      ("Phase 3", "18–36 Months", "var(--teal)", "var(--teal-light)", ["Complete the formal COA strategic plan",
        "Evaluate a satellite BSC location", "Launch ADU education initiative",
        "Full age-friendly departmental integration"]),
    ]
    tl = ['<div class="rec-banner alt"><h2>Implementation Timeline</h2><p>A three-phase roadmap from quick wins to structural change.</p></div>']
    # connector line with one circle per phase
    conn = "".join(f'<span class="tl-node" style="--c:{col}"></span>' for _, _, col, _, _ in phases)
    tl.append(f'<div class="tl-connector">{conn}</div>')
    tl.append('<div class="timeline">')
    for name, span, col, light, items in phases:
        li = "".join(f"<li>{x}</li>" for x in items)
        tl.append(f'<div class="tl-phase" style="--c:{col};background:{light}"><div class="tl-dot"></div>'
                  f'<div class="tl-head"><b>{name}</b><span>{span}</span></div><ul>{li}</ul></div>')
    tl.append('</div>')
    cta = ('<div class="cta"><h2 class="cta-title">These Are Belmont\'s Neighbors\' Voices</h2>'
           '<p class="cta-body">These recommendations reflect the voices of 1,944 Belmont residents who took '
           'the time to share what they need from their community. The data speaks clearly. The action plan is '
           'defined. Belmont\'s older residents deserve a response.</p>'
           '<blockquote class="cta-q">“Just treat us with respect. We\'re part of Belmont too, '
           'Belmont is not just about kids. it\'s about older folks too.”'
           '<span class="cta-cite">— Belmont Resident, 2025 COA Survey</span></blockquote></div>')
    return "".join(out) + "".join(tl) + cta

# ---------------------------------------------------------------------------
# Assemble nav + main
# ---------------------------------------------------------------------------
# section theme colour → 3px qsec top border accent
GRP_ACCENT = {"community": "var(--gold)", "housing": "var(--crimson)", "employment": "var(--crimson)",
              "transport": "var(--teal)", "social": "var(--navy)", "health": "var(--purple)",
              "bsc": "var(--green)", "tech": "var(--teal)", "recs": "var(--gold)"}

nav_items = []
main_html = []
for gid, label, icon, items in SECTIONS:
    nav_items.append(f'<div class="nav-group"><div class="nav-g-label">{icon} {label}</div>')
    # individual question anchors
    for it in items:
        # extract id and a short label
        sid = it.split('id="',1)[1].split('"',1)[0]
        qn = it.split('class="qnum">',1)[1].split('<',1)[0]
        title = it.split("<h3>",1)[1].split("</h3>",1)[0]
        short = (title[:42] + "…") if len(title) > 43 else title
        nav_items.append(f'<a class="nav-item" href="#{sid}" data-target="{sid}"><span class="ni-q">{qn}</span>{_h.escape(short)}</a>')
    nav_items.append('</div>')
    main_html.append(f'<div class="grp" id="grp-{gid}" style="--accent:{GRP_ACCENT.get(gid,"var(--teal)")}">'
                     f'<div class="grp-label">{icon} {label}</div>{"".join(items)}</div>')

nav_items.append('<div class="nav-group"><div class="nav-g-label">⭐ Action Plan</div>'
                 '<a class="nav-item" href="#recs" data-target="recs"><span class="ni-q">★</span>Recommendations</a></div>')
main_html.append(f'<div class="grp" id="recs" style="--accent:{GRP_ACCENT["recs"]}">'
                 f'<div class="grp-label">⭐ Recommendations</div>{rec_full_html()}</div>')

INTERACTIVE_CSS = r"""
body{padding-top:56px}
.topnav{position:fixed;top:0;left:0;right:0;height:56px;z-index:50;background:var(--navy);
 display:flex;align-items:center;justify-content:space-between;padding:0 20px;box-shadow:0 2px 14px rgba(26,58,107,.25)}
.topnav .brand{color:#fff;font-family:var(--serif);font-weight:800;font-size:18px}
.topnav .brand small{display:block;font-family:var(--sans);font-weight:600;font-size:10.5px;letter-spacing:.12em;
 text-transform:uppercase;color:var(--gold)}
.searchwrap{position:relative}
.searchwrap input{background:rgba(255,255,255,.95);border:none;border-radius:10px;padding:9px 14px;width:280px;
 font-family:inherit;font-size:13.5px;color:var(--navy)}
.searchwrap input:focus{outline:2px solid var(--gold)}
.layout{display:flex}
.sidebar{position:fixed;top:56px;bottom:0;left:0;width:240px;overflow-y:auto;background:#fff;
 border-right:1px solid var(--border);padding:14px 0 40px}
.nav-group{margin-bottom:6px}
.nav-g-label{font-size:10px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--slate);
 padding:14px 16px 4px}
.nav-item{display:flex;gap:9px;align-items:center;padding:8px 16px 8px 24px;font-size:13px;color:var(--ink);
 text-decoration:none;border-left:3px solid transparent;transition:.15s ease}
.nav-item:hover{background:#f1f6fc;color:var(--navy)}
.nav-item.active{border-left:3px solid var(--teal);background:var(--teal-light);color:var(--teal);font-weight:600}
.ni-q{font-weight:800;font-size:10.5px;color:var(--teal);min-width:26px}
.main{margin-left:240px;flex:1;min-width:0}
.breadcrumb{position:sticky;top:56px;z-index:20;background:rgba(245,248,252,.94);backdrop-filter:blur(6px);
 border-bottom:1px solid var(--border);padding:10px 28px;font-size:12.5px;color:var(--slate);font-weight:600}
.breadcrumb b{color:var(--navy)}
.grp{padding:8px 28px 10px;max-width:1080px}
.grp-label{font-family:var(--serif);font-weight:800;font-size:24px;color:var(--navy);margin:26px 0 8px;
 padding-bottom:8px;border-bottom:2px solid var(--border)}
.qsec{background:var(--card);border-radius:18px;padding:22px 24px;margin:16px 0;
 box-shadow:0 3px 14px rgba(26,58,107,.06);border-top:3px solid var(--accent,var(--teal))}
/* collapse / expand */
.qsec-toggle{margin-left:auto;flex:0 0 auto;color:var(--slate);font-size:12px;user-select:none;padding-left:8px}
.qsec-toggle::after{content:"▼";display:inline-block;transition:transform .2s ease}
.qsec.collapsed .qsec-toggle::after{transform:rotate(-90deg)}
.qsec.collapsed>*:not(.q-head){display:none}
.qsec .q-head{cursor:pointer}
/* cross-reference callout */
.crossref{margin-top:12px;font-size:12.7px;color:#10597a;background:var(--teal-light);
 border-left:4px solid var(--teal);border-radius:0 11px 11px 0;padding:11px 15px;line-height:1.5}
.crossref b{color:var(--navy);font-weight:800}
.q-head{display:flex;gap:14px;align-items:flex-start;margin-bottom:12px}
.qnum{flex:0 0 auto;background:var(--teal);color:#fff;font-family:var(--serif);font-weight:800;font-size:14px;
 padding:6px 11px;border-radius:10px;min-width:46px;text-align:center}
.q-head h3{font-size:19px;color:var(--navy);line-height:1.22}
.q-badges{margin-top:7px;display:flex;gap:7px;flex-wrap:wrap}
.q-sub{font-size:12px;font-weight:700;color:var(--slate);text-align:center;margin:10px 0 2px}
.xref{margin-top:12px;font-size:12.5px;color:#475569;background:#f3f7fc;border-radius:11px;padding:11px 14px;line-height:1.5}
.dt-wrap{margin-top:14px;border-top:1px solid var(--border);padding-top:8px}
.dt-wrap summary{cursor:pointer;font-size:12.5px;font-weight:700;color:var(--teal);list-style:none}
.dt-wrap summary::-webkit-details-marker{display:none}
.dt-wrap summary::before{content:"▸ ";color:var(--teal)}
.dt-wrap[open] summary::before{content:"▾ "}
table.dt{width:100%;border-collapse:collapse;margin-top:12px;font-size:12.5px}
table.dt th{background:var(--navy);color:#fff;text-align:left;padding:8px 10px;font-weight:700;font-size:11.5px}
table.dt th:first-child{border-top-left-radius:8px}table.dt th:last-child{border-top-right-radius:8px}
table.dt td{padding:7px 10px;border-bottom:1px solid var(--border);vertical-align:middle}
table.dt tbody tr:nth-child(even){background:#f6f9fd}
table.dt tr.hi{background:var(--gold-light)!important}
.tb-cell{display:flex;align-items:center;gap:8px;min-width:110px}
.tb-track{flex:1;height:8px;background:#e7eef7;border-radius:5px;overflow:hidden;min-width:50px}
.tb-fill{height:100%;background:var(--teal);border-radius:5px}
.tb-fill.hot{background:var(--gold)}
.tb-cell span{font-weight:700;color:var(--navy);font-size:11.5px;min-width:34px;text-align:right}
/* recommendations */
.recgrid.wide{grid-template-columns:repeat(2,1fr)}
.rec-banner{background:linear-gradient(135deg,var(--navy),var(--navy-mid));color:#fff;border-radius:18px;
 padding:26px 28px;margin:18px 0 20px;border-bottom:4px solid var(--gold)}
.rec-banner.alt{background:linear-gradient(135deg,#234e86,var(--teal))}
.rec-banner h2{font-size:26px}.rec-banner p{color:#d6e3f6;font-size:14px;margin-top:6px;max-width:760px}
.ev-title{font-size:11px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--slate);margin:14px 0 7px}
.tl-connector{display:grid;grid-template-columns:repeat(3,1fr);align-items:center;position:relative;margin:14px 0 -4px}
.tl-connector::before{content:"";position:absolute;left:16%;right:16%;top:50%;height:3px;background:linear-gradient(90deg,var(--crimson),var(--gold),var(--teal))}
.tl-node{justify-self:center;width:20px;height:20px;border-radius:50%;background:var(--c);border:3px solid #fff;
 box-shadow:0 2px 8px rgba(26,58,107,.25);position:relative;z-index:1}
.timeline{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:6px 0 8px}
.tl-phase{position:relative;background:#fff;border-radius:16px;padding:20px 20px 18px;border-top:5px solid var(--c);
 box-shadow:0 3px 14px rgba(26,58,107,.06)}
.tl-head{display:flex;flex-direction:column;margin-bottom:10px}
.tl-head b{font-family:var(--serif);font-size:19px;color:var(--navy)}
.tl-head span{font-size:12px;font-weight:700;color:var(--c)}
.tl-phase ul{list-style:none;display:flex;flex-direction:column;gap:7px}
.tl-phase li{font-size:12.7px;color:#3a4757;padding-left:18px;position:relative;line-height:1.4}
.tl-phase li::before{content:"●";position:absolute;left:0;color:var(--c);font-size:9px;top:3px}
.cta{background:var(--navy);border-radius:18px;padding:32px;margin:22px 0 10px;text-align:center}
.cta-title{font-family:var(--serif);font-weight:800;font-size:28px;color:#fff;line-height:1.15;max-width:760px;margin:0 auto}
.cta-body{color:#cfdcf0;font-size:14px;max-width:720px;margin:16px auto 0;line-height:1.6}
.cta-q{font-family:var(--serif);font-style:italic;font-size:21px;color:#fff;line-height:1.4;max-width:760px;
 margin:22px auto 0;border-left:4px solid var(--gold);background:rgba(255,255,255,.06);
 border-radius:0 12px 12px 0;padding:18px 22px;text-align:left}
.cta-cite{display:block;font-style:normal;color:var(--gold);font-weight:700;font-size:13px;margin-top:12px}
#btt.show{opacity:1!important;pointer-events:auto!important}
#btt:hover{background:var(--teal)}
/* ---- cross-reference related-question tags ---- */
.crossref-tag a:hover{filter:brightness(.95);text-decoration:underline}
/* ---- Q45 resident voices summary cards ---- */
.bsc-voice-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:20px}
.bvs{border-radius:12px;padding:14px;text-align:center}
.bvs .bvs-n{font-family:var(--serif);font-size:28px;font-weight:800;line-height:1.05}
.bvs .bvs-t{font-size:12px;margin-top:4px;font-weight:600}
.bvs.a{background:var(--green-light);border-top:3px solid var(--green)} .bvs.a .bvs-n{color:var(--green)} .bvs.a .bvs-t{color:#1c5738}
.bvs.b{background:var(--crimson-light);border-top:3px solid var(--crimson)} .bvs.b .bvs-n{color:var(--crimson)} .bvs.b .bvs-t{color:#7c1d15}
.bvs.c{background:var(--gold-light);border-top:3px solid var(--gold)} .bvs.c .bvs-n{color:#a16207} .bvs.c .bvs-t{color:#7a560f}
.bsc-voices-h{font-family:var(--serif);font-size:18px;color:var(--navy);margin-bottom:10px}
/* ---- age comparison mode ---- */
.compare-toggle{display:inline-flex;align-items:center;gap:7px;background:var(--bg);border:1.5px solid var(--border);border-radius:20px;padding:5px 12px;font-size:11.5px;font-weight:600;color:var(--slate);cursor:pointer;transition:.18s ease;margin-top:10px;font-family:var(--sans)}
.compare-toggle:hover,.compare-toggle.active{background:var(--teal);color:#fff;border-color:var(--teal)}
.age-compare-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:14px}
.age-compare-grid .ac-panel{background:var(--bg);border-radius:12px;padding:12px}
.age-compare-grid .ac-label{font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:.06em;color:var(--slate);margin-bottom:8px}
.age-compare-grid canvas{max-width:100%}
/* ---- flag for action ---- */
.flag-btn{background:transparent;border:1.5px solid var(--border);border-radius:8px;padding:4px 10px;font-size:11px;font-weight:700;color:var(--slate);cursor:pointer;font-family:var(--sans);transition:.15s ease;white-space:nowrap;margin-top:10px}
.flag-btn:hover{border-color:var(--gold);color:var(--gold)}
.flag-btn.flagged{background:var(--gold);color:#fff;border-color:var(--gold)}
#actionPanel{position:fixed;right:0;top:0;bottom:0;width:300px;background:#fff;box-shadow:-4px 0 24px rgba(26,58,107,.18);z-index:1000;transform:translateX(100%);transition:transform .25s ease;display:flex;flex-direction:column}
#actionPanel.open{transform:translateX(0)}
#actionPanel .ap-head{background:var(--navy);color:#fff;padding:18px 20px;display:flex;justify-content:space-between;align-items:center}
#actionPanel .ap-head h3{font-family:var(--serif);font-size:18px}
#actionPanel .ap-close{background:transparent;border:1.5px solid rgba(255,255,255,.5);color:#fff;border-radius:8px;padding:4px 10px;cursor:pointer;font-size:13px}
#actionPanel .ap-body{flex:1;overflow-y:auto;padding:16px}
#actionPanel .ap-item{background:var(--bg);border-radius:10px;padding:12px;margin-bottom:10px;border-left:4px solid var(--teal);font-size:13px;position:relative}
#actionPanel .ap-item .ap-remove{position:absolute;top:8px;right:8px;background:transparent;border:none;color:var(--slate);cursor:pointer;font-size:14px}
#actionPanel .ap-foot{padding:14px 16px;border-top:1px solid var(--border)}
#actionPanel .ap-export{width:100%;background:var(--navy);color:#fff;border:none;border-radius:10px;padding:11px;font-family:var(--sans);font-size:13.5px;font-weight:700;cursor:pointer;transition:.18s ease}
#actionPanel .ap-export:hover{background:var(--teal)}
#actionToggle{position:fixed;bottom:120px;right:24px;z-index:999;background:var(--gold);color:#fff;border:none;border-radius:50%;width:50px;height:50px;font-size:20px;cursor:pointer;box-shadow:0 4px 14px rgba(200,153,42,.45);transition:.2s ease}
#actionToggle .ap-count{position:absolute;top:-4px;right:-4px;background:var(--crimson);color:#fff;border-radius:50%;width:18px;height:18px;font-size:10px;font-weight:800;display:flex;align-items:center;justify-content:center;font-family:var(--sans)}
/* ---- Enhancement 8: search highlight ---- */
mark.search-hl{background:#fef08a;color:#713f12;border-radius:3px;padding:0 2px}
/* ---- Enhancement 9: keyboard focus state on nav items ---- */
.nav-item:focus{outline:2px solid var(--gold);outline-offset:-2px;background:var(--teal-light)}
/* ---- interactive footer ---- */
.ix-foot{background:var(--navy);color:#c7d3ea;border-radius:18px;padding:22px 24px;margin:24px 0 10px}
.ix-foot h4{color:#fff;font-size:16px}
.ix-foot p{font-size:12px;margin-top:5px;color:#9fb3d4;line-height:1.55}
@media(max-width:900px){
 .sidebar{display:none}.main{margin-left:0}.searchwrap input{width:150px}
 .recgrid.wide{grid-template-columns:1fr}.timeline{grid-template-columns:1fr}
 .bsc-voice-stats{grid-template-columns:1fr}.age-compare-grid{grid-template-columns:1fr}
 #actionPanel{width:84vw}
}
"""

BODY = (
  '<div id="scrollProgress" style="position:fixed;top:0;left:0;width:0%;height:3px;z-index:9999;'
  'background:linear-gradient(90deg,#1a3a6b,#2b7a9e,#c8992a,#a63228);transition:width .1s linear;pointer-events:none;"></div>'
  '<div class="topnav"><div class="brand">Belmont COA Data Explorer'
  '<small>Older Residents Needs Assessment · 2025</small></div>'
  '<div class="searchwrap"><input id="search" type="text" placeholder="Search questions…" autocomplete="off">'
  '<span id="searchCount" style="font-size:11.5px;color:#acc2e4;font-style:italic;white-space:nowrap;"></span></div></div>'
  '<div class="layout"><aside class="sidebar">' + "".join(nav_items) + '</aside>'
  '<div class="main"><div class="breadcrumb" id="crumb">Community &amp; Values</div>'
  + "".join(main_html)
  + '<footer class="ix-foot"><h4>Town of Belmont · Council on Aging &amp; Beech Street Center</h4>'
    '<p>Interactive data explorer · 1,944 survey responses (age 60+), April–May 2025 · '
    'ACS 2019–2023 &amp; UMass Donahue Institute projections.</p>'
    '<div class="gen-line">Data as of October 2025 · Report Version 1.0 · Generated by the Center for Social &amp; '
    'Demographic Research on Aging, UMass Boston · <span id="genDate"></span></div></footer>'
  + '</div></div>'
  '<button id="btt" onclick="window.scrollTo({top:0,behavior:\'smooth\'})" style="position:fixed;bottom:24px;right:24px;'
  'z-index:999;background:var(--navy);color:#fff;border:none;border-radius:50%;width:46px;height:46px;font-size:20px;'
  'cursor:pointer;box-shadow:0 4px 14px rgba(26,58,107,.3);transition:.2s ease;opacity:0;pointer-events:none">↑</button>'
  '<button class="aa-btn" onclick="toggleHC()" title="Toggle high-contrast accessible mode">AA</button>'
  '<button id="actionToggle" title="Open Action List">🚩<span class="ap-count" id="apCount" style="display:none">0</span></button>'
  '<div id="actionPanel"><div class="ap-head"><h3>🚩 Action List</h3>'
  '<button class="ap-close" onclick="document.getElementById(\'actionPanel\').classList.remove(\'open\')">✕ Close</button></div>'
  '<div class="ap-body" id="apBody"><p style="color:var(--slate);font-size:13px;text-align:center;padding:20px 0;">'
  'Click the 🚩 flag icon on any question section to add findings here.</p></div>'
  '<div class="ap-foot"><button class="ap-export" onclick="exportActionList()">📋 Copy All Findings</button></div></div>'
)

INIT = """
const D = __DATA__;
""" + "\n".join(charts) + """
document.querySelectorAll('.carousel').forEach(initCarousel);

// active nav + breadcrumb via IntersectionObserver
const crumb=document.getElementById('crumb');
const navLinks=[].slice.call(document.querySelectorAll('.nav-item'));
const grpLabels={};document.querySelectorAll('.grp').forEach(g=>{grpLabels[g.id]=g.querySelector('.grp-label').textContent;});
const io=new IntersectionObserver((ents)=>{ents.forEach(e=>{if(e.isIntersecting){
  const id=e.target.id;navLinks.forEach(a=>a.classList.toggle('active',a.dataset.target===id));
  const grp=e.target.closest('.grp');const sect=grp?grpLabels[grp.id]:'';
  const t=e.target.querySelector('h3');let q=t?t.textContent.trim():'';
  if(q.length>54)q=q.slice(0,53)+'…';
  crumb.innerHTML='<b>'+sect+'</b>'+(q?' › '+q:'');
}});},{rootMargin:'-58px 0px -70% 0px',threshold:0});
document.querySelectorAll('.qsec, #recs').forEach(s=>io.observe(s));

// collapse / expand question sections via header click
document.querySelectorAll('.qsec .q-head').forEach(h=>{h.addEventListener('click',(ev)=>{
  if(ev.target.closest('a,summary,button'))return;
  h.closest('.qsec').classList.toggle('collapsed');});});

// back-to-top visibility
const btt=document.getElementById('btt');
if(btt)window.addEventListener('scroll',()=>{btt.classList.toggle('show',window.scrollY>400);});

// search filter + highlighting + result count — see Enhancement 8 in INTERACTIVE_EXTRA_JS

// resize redraw for treemap/wordcloud
window.addEventListener('resize',()=>{clearTimeout(window._rt);window._rt=setTimeout(()=>{
 if(document.getElementById('iQ33'))treemap(document.getElementById('iQ33'),D.q33_programs);
 if(document.getElementById('iQ28'))wordcloud(document.getElementById('iQ28'),D.q28_conditions);},250);});
"""

INTERACTIVE_EXTRA_JS = r'''
// ===== Enhancement 9: Side-by-Side Age Comparison Mode =====
const AGE_COMPARE_DATA = {
  "sec-iQ2":  { labels:["Very Important","Somewhat Important","Slightly Important","Not at All Important"], ages:{"Age 60–69":[47,38,9,6],"Age 70–79":[62,29,6,3],"Age 80+":[70,22,5,3]} },
  "sec-iQ13": { labels:["No limitations","Some limitations","Does not drive"], ages:{"Age 60–69":[85,11,4],"Age 70–79":[72,22,6],"Age 80+":[45,32,23]} },
  "sec-iQ16": { labels:["Completely/Very Satisfied","Somewhat Satisfied","Slightly/Not at All"], ages:{"Age 60–69":[51,35,14],"Age 70–79":[49,30,21],"Age 80+":[36,40,24]} },
  "sec-iQ25": { labels:["Currently/Recently Caregiving"], ages:{"Age 60–69":[49],"Age 70–79":[40],"Age 80+":[31]} },
  "sec-iQ30": { labels:["Have used BSC programs"], ages:{"Age 60–69":[32],"Age 70–79":[56],"Age 80+":[60]} }
};
const AGECOL_COMPARE = { "Age 60–69":"var(--teal)", "Age 70–79":"var(--gold)", "Age 80+":"var(--crimson)" };
function toggleAgeCompare(btn, sectionId) {
  const section = document.getElementById(sectionId); if (!section) return;
  const existing = section.querySelector(".age-compare-grid");
  if (existing) {
    // Enhancement 10: destroy all charts inside before removing the DOM nodes
    existing.querySelectorAll("canvas").forEach(function(c){ if (c.id) destroyChart(c.id); });
    existing.remove(); btn.classList.remove("active"); btn.textContent = "⊞ Compare by Age"; return;
  }
  btn.classList.add("active"); btn.textContent = "✕ Close Comparison";
  const data = AGE_COMPARE_DATA[sectionId]; if (!data) return;
  const grid = document.createElement("div"); grid.className = "age-compare-grid fade-in in";
  Object.keys(data.ages).forEach(function(age){
    const panel = document.createElement("div"); panel.className = "ac-panel";
    const cid = "ac_" + sectionId.replace(/[^a-z0-9]/gi,"") + "_" + age.replace(/[^a-z0-9]/gi,"");
    panel.innerHTML = '<div class="ac-label" style="color:' + AGECOL_COMPARE[age] + '">' + age + '</div><div style="position:relative;height:180px"><canvas id="' + cid + '"></canvas></div>';
    grid.appendChild(panel);
    setTimeout(function(){
      const vals = data.ages[age];
      vbar(cid, data.labels.map(function(l,i){ return {label:l, value:vals[i], color:AGECOL_COMPARE[age]}; }), { maxY: Math.max.apply(null, vals) * 1.15 });
    }, 50);
  });
  const anchor = section.querySelector(".chart-box");
  if (anchor && anchor.parentNode) { anchor.parentNode.insertBefore(grid, anchor.nextSibling); }
  else { const dt = section.querySelector(".dt-wrap"); if (dt) section.insertBefore(grid, dt); else section.appendChild(grid); }
}
function initAgeCompare() {
  ["sec-iQ2","sec-iQ13","sec-iQ16","sec-iQ25","sec-iQ30"].forEach(function(sid){
    const section = document.getElementById(sid); if (!section) return;
    const head = section.querySelector(".q-head"); if (!head) return;
    if (head.querySelector(".compare-toggle")) return;
    const btn = document.createElement("button"); btn.className = "compare-toggle"; btn.textContent = "⊞ Compare by Age";
    btn.addEventListener("click", function(e){ e.stopPropagation(); toggleAgeCompare(btn, sid); });
    const tog = head.querySelector(".qsec-toggle");
    if (tog) head.insertBefore(btn, tog); else head.appendChild(btn);
  });
}

// ===== Enhancement 10: Flag for Action =====
let flaggedItems = [];
function initFlagButtons() {
  document.querySelectorAll(".qsec").forEach(function(section){
    const head = section.querySelector(".q-head"); if (!head) return;
    if (head.querySelector(".flag-btn")) return;
    const btn = document.createElement("button"); btn.className = "flag-btn"; btn.textContent = "🚩 Flag"; btn.title = "Add to Action List";
    btn.addEventListener("click", function(e){
      e.stopPropagation();
      const h3 = section.querySelector("h3"); const insight = section.querySelector(".insight");
      const title = h3 ? h3.textContent.trim() : "Finding";
      const finding = insight ? insight.textContent.replace("📋 Copy","").trim() : "";
      const id = section.id;
      if (flaggedItems.find(function(f){ return f.id === id; })) {
        flaggedItems = flaggedItems.filter(function(f){ return f.id !== id; });
        btn.classList.remove("flagged"); btn.textContent = "🚩 Flag";
      } else {
        flaggedItems.push({ id:id, title:title, finding:finding });
        btn.classList.add("flagged"); btn.textContent = "✓ Flagged";
      }
      updateActionPanel();
    });
    const tog = head.querySelector(".qsec-toggle");
    if (tog) head.insertBefore(btn, tog); else head.appendChild(btn);
  });
  const at = document.getElementById("actionToggle");
  if (at) at.addEventListener("click", function(){ document.getElementById("actionPanel").classList.toggle("open"); });
}
function updateActionPanel() {
  const body = document.getElementById("apBody"), count = document.getElementById("apCount");
  if (!body || !count) return;
  count.textContent = flaggedItems.length;
  count.style.display = flaggedItems.length > 0 ? "flex" : "none";
  if (flaggedItems.length === 0) {
    body.innerHTML = '<p style="color:var(--slate);font-size:13px;text-align:center;padding:20px 0;">Click the 🚩 flag icon on any question section to add findings here.</p>';
    return;
  }
  body.innerHTML = flaggedItems.map(function(f,i){
    return '<div class="ap-item"><button class="ap-remove" onclick="removeFlagItem(' + i + ')" title="Remove">✕</button>'
      + '<div style="font-weight:700;color:var(--navy);margin-bottom:5px;font-size:12.5px;">' + f.title + '</div>'
      + '<div style="font-size:12px;color:var(--slate);">' + (f.finding ? (f.finding.substring(0,120) + (f.finding.length > 120 ? "…" : "")) : "No finding text") + '</div></div>';
  }).join("");
}
window.removeFlagItem = function(idx) {
  const id = flaggedItems[idx].id; flaggedItems.splice(idx, 1);
  const section = document.getElementById(id);
  if (section) { const b = section.querySelector(".flag-btn"); if (b) { b.classList.remove("flagged"); b.textContent = "🚩 Flag"; } }
  updateActionPanel();
};
window.exportActionList = function() {
  if (flaggedItems.length === 0) { alert("No findings flagged yet."); return; }
  const text = "BELMONT COA NEEDS ASSESSMENT 2025 — ACTION LIST\n" + "Generated: " + new Date().toLocaleDateString() + "\n\n"
    + flaggedItems.map(function(f,i){ return (i+1) + ". " + f.title + "\n   " + (f.finding || "See report for details"); }).join("\n\n");
  navigator.clipboard.writeText(text).then(function(){
    const b = document.querySelector(".ap-export"); if (b) { b.textContent = "✓ Copied to clipboard!"; setTimeout(function(){ b.textContent = "📋 Copy All Findings"; }, 2500); }
  });
};

// ===== Enhancement 7: Scroll Progress Bar =====
(function initScrollProgress() {
  const bar = document.getElementById('scrollProgress');
  if (!bar) return;
  window.addEventListener('scroll', function() {
    const scrolled = window.scrollY;
    const total = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.width = (total > 0 ? (scrolled / total * 100) : 0) + '%';
  }, { passive: true });
})();

// ===== Enhancement 8: Search filter + text highlighting + result count =====
(function initSearch() {
  const search = document.getElementById('search');
  if (!search) return;
  search.addEventListener('input', function() {
    const q = search.value.trim().toLowerCase();
    // Remove all existing highlights first
    document.querySelectorAll('mark.search-hl').forEach(function(m) {
      const parent = m.parentNode;
      parent.replaceChild(document.createTextNode(m.textContent), m);
      parent.normalize();
    });
    // Filter sections
    document.querySelectorAll('.qsec').forEach(function(s) {
      const t = s.dataset.search || '';
      s.style.display = (!q || t.indexOf(q) >= 0) ? '' : 'none';
    });
    document.querySelectorAll('.grp').forEach(function(g) {
      const any = [].slice.call(g.querySelectorAll('.qsec')).some(function(s) { return s.style.display !== 'none'; });
      if (g.id !== 'recs') g.style.display = (any || !q) ? '' : 'none';
    });
    // Highlight matching text inside visible sections
    if (q.length >= 2) {
      const re = new RegExp('(' + q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi');
      document.querySelectorAll('.qsec').forEach(function(sec) {
        if (sec.style.display === 'none') return;
        const walker = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT, {
          acceptNode: function(n) {
            if (['SCRIPT','STYLE','CANVAS','MARK'].indexOf(n.parentNode.nodeName) >= 0) return NodeFilter.FILTER_REJECT;
            re.lastIndex = 0;
            return re.test(n.textContent) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_SKIP;
          }
        });
        const nodes = [];
        while (walker.nextNode()) nodes.push(walker.currentNode);
        nodes.forEach(function(node) {
          const frag = document.createDocumentFragment();
          const parts = node.textContent.split(re);
          parts.forEach(function(part) {
            re.lastIndex = 0;
            if (part && re.test(part)) {
              const mark = document.createElement('mark');
              mark.className = 'search-hl';
              mark.textContent = part;
              frag.appendChild(mark);
            } else {
              frag.appendChild(document.createTextNode(part));
            }
            re.lastIndex = 0;
          });
          node.parentNode.replaceChild(frag, node);
        });
      });
    }
    // Show result count
    const visCount = [].slice.call(document.querySelectorAll('.qsec')).filter(function(s) { return s.style.display !== 'none'; }).length;
    const countEl = document.getElementById('searchCount');
    if (countEl) countEl.textContent = q ? (visCount + ' section' + (visCount !== 1 ? 's' : '') + ' found') : '';
  });
})();

// ===== Enhancement 9: Keyboard navigation for sidebar =====
(function initKeyboardNav() {
  const navItems = [].slice.call(document.querySelectorAll('.nav-item'));
  if (!navItems.length) return;
  navItems.forEach(function(item, i) {
    item.setAttribute('tabindex', '0');
    item.addEventListener('keydown', function(e) {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        const next = navItems[i + 1];
        if (next) { next.focus(); next.scrollIntoView({ block: 'nearest' }); }
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        const prev = navItems[i - 1];
        if (prev) { prev.focus(); prev.scrollIntoView({ block: 'nearest' }); }
      } else if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        item.click();
        const target = document.getElementById(item.dataset.target);
        if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      } else if (e.key === 'Home') {
        e.preventDefault();
        navItems[0].focus();
      } else if (e.key === 'End') {
        e.preventDefault();
        navItems[navItems.length - 1].focus();
      }
    });
  });
})();

// ===== Universal: high-contrast toggle + render date =====
window.hcMode = false;
window.toggleHC = function(){ window.hcMode = !window.hcMode; document.body.classList.toggle("hc", window.hcMode); };
initAgeCompare();
initFlagButtons();
(function(){ const gd = document.getElementById("genDate"); if (gd) gd.textContent = "Rendered " + new Date().toLocaleDateString("en-US", {month:"long", day:"numeric", year:"numeric"}); })();
'''

def main():
    dd = dict(D); dd["EXTRA"] = EXTRA
    init = INIT.replace("__DATA__", json.dumps(dd, ensure_ascii=False))
    css = A.CSS + INTERACTIVE_CSS
    html = (
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Belmont COA — Interactive Data Explorer</title>' + C.FONTS +
        '<style>' + css + '</style></head><body>' + BODY +
        '<script>' + C.chartjs() + '</script>' +
        '<script>' + A.HELPERS_JS + '</script>' +
        '<script>window.addEventListener("load",function(){' + init + INTERACTIVE_EXTRA_JS + '});</script>' +
        '</body></html>'
    )
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", OUT, round(len(html)/1024), "KB")

if __name__ == "__main__":
    main()
