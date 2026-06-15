# -*- coding: utf-8 -*-
"""Shared assets + extracted data for the three Belmont COA deliverables.
All numbers are extracted directly from the BCOA Needs Assessment Report (Nov 2025)
appendix tables and body figures, and the Executive Summary. No fabricated values.
"""
import os, json

HERE = os.path.dirname(os.path.abspath(__file__))
# chartjs.min.js lives in the sibling "Brookline analysis" folder (one level up).
_CHARTJS_CANDIDATES = [
    os.path.join(HERE, "Brookline analysis", "chartjs.min.js"),
    os.path.join(HERE, os.pardir, "Brookline analysis", "chartjs.min.js"),
]
CHARTJS_PATH = next((p for p in _CHARTJS_CANDIDATES if os.path.exists(p)), _CHARTJS_CANDIDATES[-1])

def chartjs():
    with open(CHARTJS_PATH, "r", encoding="utf-8") as f:
        return f.read()

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800'
         '&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">')

# ---------------------------------------------------------------------------
# DATA  (Q-numbers match the report's Appendix A)
# ---------------------------------------------------------------------------
AGES = ["Age 60–69", "Age 70–79", "Age 80+", "All Ages"]

DATA = {
  # ---- Section 1: Community & Values -------------------------------------
  "q2_importance": {  # by age group, across importance levels
    "levels": ["Very Important", "Somewhat Important", "Slightly Important", "Not at All Important"],
    "Age 60–69": [47, 38, 9, 6], "Age 70–79": [62, 29, 6, 3],
    "Age 80+": [70, 22, 5, 3], "All Ages": [58, 31, 7, 4]
  },
  "q1_residence": [  # all ages
    {"label": "Fewer than 5 years", "value": 3}, {"label": "5–14 years", "value": 9},
    {"label": "15–24 years", "value": 13}, {"label": "25–34 years", "value": 24},
    {"label": "35–44 years", "value": 18}, {"label": "45 years or longer", "value": 33}
  ],
  "q5_officials": {  # stacked, by length of residence
    "groups": ["Fewer than 15 yrs", "15–24 yrs", "25–34 yrs", "35–44 yrs", "45+ yrs"],
    "Strongly agree / Agree": [37, 36, 41, 35, 23],
    "Neither agree nor disagree": [42, 41, 35, 35, 34],
    "Disagree / Strongly disagree": [21, 24, 25, 31, 43]
  },
  "q5_overall": {"Agree": 33, "Neither": 36, "Disagree": 31},
  "q6_contact": {"Yes": 50, "No": 50,
                 "by_age_no": {"Age 60–69": 57, "Age 70–79": 46, "Age 80+": 45}},

  # ---- Section 2: Housing & Finance --------------------------------------
  "q41_hardship": [  # among the 19% (n=372) who reported difficulty
    {"label": "Home maintenance", "value": 55}, {"label": "Real estate taxes", "value": 35},
    {"label": "Car repairs / maintenance", "value": 30}, {"label": "Utility bills", "value": 22},
    {"label": "Food", "value": 15}, {"label": "Medical needs", "value": 13},
    {"label": "Rent or mortgage", "value": 13}
  ],
  "q9_modifications": [
    {"label": "Does not need modifications", "value": 55, "color": "var(--slate)"},
    {"label": "Needs & can afford", "value": 33, "color": "var(--green)"},
    {"label": "Needs but cannot afford", "value": 8, "color": "var(--crimson)"},
    {"label": "Needs but not responsible", "value": 4, "color": "var(--gold)"}
  ],
  "q10_repairs": [
    {"label": "Does not need repairs", "value": 52, "color": "var(--slate)"},
    {"label": "Needs & can afford", "value": 28, "color": "var(--green)"},
    {"label": "Needs but cannot afford", "value": 14, "color": "var(--crimson)"},
    {"label": "Needs but not responsible", "value": 6, "color": "var(--gold)"}
  ],
  "q11_housing": {  # preferred future housing by age
    "types": ["Smaller single-family home", "Apartment / condo / townhome",
              "Senior independent living", "Assisted living / CCRC",
              "Accessory dwelling unit (ADU)", "Multigenerational home",
              "Multi-family home", "Affordable housing", "Cohousing"],
    "Age 60–69": [50, 42, 24, 7, 9, 9, 11, 7, 7],
    "Age 70–79": [32, 35, 29, 19, 10, 9, 8, 7, 4],
    "Age 80+":   [16, 21, 29, 30, 7, 9, 4, 10, 2],
    "All Ages":  [35, 34, 26, 17, 9, 9, 8, 8, 4]
  },
  "cost_burden": {  # ACS, % spending 30%+ of income on housing
    "groups": ["All householders", "Householders 65+"],
    "Homeowners": [23, 37], "Renters": [40, 52]
  },

  # ---- Section 3: Transportation & Walkability ---------------------------
  "q13_driving": {  # stacked by age
    "groups": ["Age 60–69", "Age 70–79", "Age 80+", "All Ages"],
    "Drives, no limitations": [85, 72, 45, 71],
    "Drives with some limitations": [11, 22, 32, 20],
    "Does not drive": [4, 6, 23, 9]
  },
  "q14_difficulties": {  # by driving status, among those with ≥1 difficulty
    "barriers": ["Lack of maintained sidewalks", "Public transit unavailable / inconvenient",
                 "Physical limitations", "Transport not available where needed",
                 "No one to depend on for a ride", "Cost too much"],
    "Does not drive":   [52, 24, 29, 22, 20, 14],
    "Drives w/ limits": [43, 34, 16, 20, 11, 12],
    "Drives, no limits":[30, 30, 4, 12, 5, 7]
  },
  "q16_walk": {  # stacked by age
    "groups": ["Age 60–69", "Age 70–79", "Age 80+", "All Ages"],
    "Completely / Very satisfied": [51, 49, 36, 47],
    "Somewhat satisfied": [35, 30, 40, 34],
    "Slightly / Not at all satisfied": [14, 21, 24, 19]
  },
  "q12_modes": [  # all ages, top
    {"label": "Drive myself", "value": 85}, {"label": "Walk", "value": 59},
    {"label": "MBTA buses", "value": 35}, {"label": "Partner / child drives me", "value": 19},
    {"label": "MBTA commuter rail", "value": 17}, {"label": "Taxi / ride share", "value": 15},
    {"label": "Bike", "value": 14}, {"label": "Friends / neighbors", "value": 6},
    {"label": "BelderBus (BSC)", "value": 4}, {"label": "MBTA, the Ride", "value": 1}
  ],
  "q15_missed": {"groups": ["All respondents", "Drives w/ limits", "Does not drive"],
                 "values": [4, 8, 18]},
  "q17_walk_reasons": [
    {"label": "Exercise", "value": 83}, {"label": "Reach local businesses", "value": 49},
    {"label": "Errands (post office, bank)", "value": 48}, {"label": "Get to public transit", "value": 35},
    {"label": "Socialize with others", "value": 33}, {"label": "Go to a park", "value": 31},
    {"label": "Go to the library", "value": 26}, {"label": "Walk the dog", "value": 20},
    {"label": "Go to the Beech Street Center", "value": 18}, {"label": "Grocery shopping", "value": 18}
  ],

  # ---- Section 4: Health, Disability & Caregiving ------------------------
  "q21_impairment": [  # community-limiting impairment by age
    {"label": "Age 60–69", "value": 7}, {"label": "Age 70–79", "value": 9},
    {"label": "Age 80+", "value": 31}, {"label": "All Ages", "value": 13}
  ],
  "acs_disability": [  # ACS 65+
    {"label": "No disability", "value": 75, "color": "var(--slate)"},
    {"label": "One disability", "value": 14, "color": "var(--teal)"},
    {"label": "Two or more disabilities", "value": 11, "color": "var(--crimson)"}
  ],
  "q25_caregiving": [
    {"label": "Age 60–69", "value": 49}, {"label": "Age 70–79", "value": 40},
    {"label": "Age 80+", "value": 31}, {"label": "All Ages", "value": 41}
  ],
  "q27_deterioration": {  # challenging vs easy caregivers (Fig 33)
    "areas": ["Social life deteriorated", "Mental health worsened",
              "Physical health worsened", "Finances declined"],
    "Found caregiving challenging": [50, 39, 32, 23],
    "Found it easy / neutral": [10, 6, 8, 4]
  },
  "q29_supports": [
    {"label": "Informal family & friends", "value": 40}, {"label": "Formal in-home caregiver", "value": 39},
    {"label": "On-call medical professionals", "value": 21}, {"label": "Informational resources", "value": 20},
    {"label": "Transportation", "value": 18}, {"label": "Support groups", "value": 14},
    {"label": "Adult day program", "value": 12}, {"label": "Respite care", "value": 11}
  ],
  "q28_conditions": [  # word cloud
    {"label": "Frailty / mobility impairment", "value": 60}, {"label": "Chronic disease", "value": 30},
    {"label": "Recovering from surgery", "value": 28}, {"label": "Alzheimer's / dementia", "value": 27},
    {"label": "Undiagnosed forgetfulness", "value": 26}, {"label": "Psychological condition", "value": 22},
    {"label": "Sensory impairment", "value": 20}, {"label": "Intellectual / developmental", "value": 7}
  ],
  "q23_substance": {"yes": 25, "no": 75, "age60s": 32},

  # ---- Section 5: Beech Street Center ------------------------------------
  "q30_participation": [
    {"label": "Age 60–69", "value": 32}, {"label": "Age 70–79", "value": 56}, {"label": "Age 80+", "value": 60}
  ],
  "q30_frequency": [
    {"label": "2+ times a week", "value": 17}, {"label": "About once a week", "value": 10},
    {"label": "A few times a month", "value": 13}, {"label": "About once a month", "value": 12},
    {"label": "A few times a year", "value": 48}
  ],
  "q31_barriers": {  # by attendance frequency (Fig 38)
    "barriers": ["Don't know what's offered", "Still working", "Don't need the services",
                 "Not interested in programs", "Don't identify with people there",
                 "Don't have time", "Participate elsewhere", "Lack of parking"],
    "Regular use": [9, 11, 23, 15, 6, 14, 10, 17],
    "A few times a year": [20, 22, 30, 22, 15, 16, 15, 10],
    "Never": [69, 34, 31, 23, 14, 13, 6, 3]
  },
  "q32_facilitators": {  # by attendance frequency (Fig 39)
    "facilitators": ["More knowledge about programs", "Programs better suited to my needs",
                     "Programs offered at night", "Programs offered on weekends",
                     "More people like myself", "Included residents of all ages",
                     "Cost reduced or eliminated", "More remote programs"],
    "Regular use": [15, 27, 28, 34, 16, 6, 22, 11],
    "A few times a year": [35, 33, 22, 19, 18, 13, 12, 10],
    "Never": [42, 24, 14, 14, 15, 14, 7, 8]
  },
  "q33_programs": [  # all ages, treemap; cat = color category
    {"label": "Guest speakers / lectures", "value": 52, "cat": "education"},
    {"label": "Indoor exercise", "value": 43, "cat": "fitness"},
    {"label": "Educational courses", "value": 40, "cat": "education"},
    {"label": "Arts programs", "value": 34, "cat": "arts"},
    {"label": "Wellness programs", "value": 34, "cat": "wellness"},
    {"label": "Performances", "value": 32, "cat": "arts"},
    {"label": "Outdoor exercise", "value": 30, "cat": "fitness"},
    {"label": "Technology skills", "value": 27, "cat": "education"},
    {"label": "Day trips", "value": 23, "cat": "social"},
    {"label": "Volunteer opportunities", "value": 23, "cat": "social"},
    {"label": "Evening / weekend activities", "value": 22, "cat": "social"},
    {"label": "Recreational activities", "value": 18, "cat": "social"}
  ],
  "q34_services": [
    {"label": "Information / referral on local resources", "value": 41},
    {"label": "Professional services (legal, financial)", "value": 28},
    {"label": "Transportation to medical appointments", "value": 22},
    {"label": "In-home programs", "value": 22},
    {"label": "Non-medical transportation", "value": 19},
    {"label": "Caregiver programs", "value": 15},
    {"label": "Lunch / food offerings", "value": 14},
    {"label": "Mental health services", "value": 9}
  ],
  "q36_info": [  # all ages
    {"label": "The Belmont Voice (newspaper)", "value": 59}, {"label": "Print newsletter", "value": 44},
    {"label": "Online newsletter", "value": 36}, {"label": "Email or text", "value": 33},
    {"label": "Town of Belmont website", "value": 26}, {"label": "COA website", "value": 22},
    {"label": "Word of mouth", "value": 14}, {"label": "Public postings / flyers", "value": 9},
    {"label": "Social media", "value": 8}, {"label": "Local public-access TV", "value": 4}
  ],
  "q37_tech": {  # stacked, all ages
    "tasks": ["Finding information online", "Submitting applications online",
              "Purchasing & managing money online", "Staying safe online",
              "Virtual medical appointments", "Registering for events online"],
    "I am confident": [82, 75, 77, 63, 71, 79],
    "I need more practice": [9, 10, 7, 17, 8, 8],
    "I am not confident": [4, 7, 6, 13, 6, 5],
    "N/A — I don't do these": [5, 8, 10, 7, 15, 8]
  },

  # ---- Section 6: Inclusion & Social Connection --------------------------
  "q20_exclusion": [  # among the 23% who felt excluded (Fig 28)
    {"label": "Age", "value": 42}, {"label": "Income", "value": 28},
    {"label": "Political views", "value": 28}, {"label": "Other reason", "value": 22},
    {"label": "Disability", "value": 12}
  ],
  "q18_social": {  # Fig 27 — by mode, by frequency
    "modes": ["Get together in person", "Talk on phone / FaceTime / Zoom", "Email / social media"],
    "Every day": [24, 44, 60], "Weekly": [45, 38, 25],
    "Monthly": [25, 14, 9], "A few times a year or never": [6, 4, 6]
  },
  "q19_neighbor": {"Yes": 86, "No": 14},

  # ---- demographics (ACS / Donahue) for infographic ----------------------
  "population": [
    {"year": "2010", "value": 5308, "proj": False}, {"year": "2020", "value": 6229, "proj": False},
    {"year": "2030", "value": 6999, "proj": True}, {"year": "2035", "value": 7250, "proj": True}
  ],

  # ---- Q22: % who do NOT have sufficient help to meet their needs ---------
  "q22_help": [
    {"label": "Has an impairment", "value": 15}, {"label": "No impairment", "value": 4},
    {"label": "Lives alone", "value": 7}, {"label": "Does not live alone", "value": 4}
  ],
  # ---- Q26: caregiving difficulty by age (Fig 32) ------------------------
  "q26_difficulty": {
    "groups": ["Age 60–69", "Age 70–79", "Age 80+"],
    "Very / somewhat easy": [19, 23, 27],
    "Neither easy nor challenging": [15, 22, 16],
    "Very / somewhat challenging": [66, 55, 57]
  },
  # ---- Q38: employment status by age -------------------------------------
  "q38_employment": {
    "groups": ["Age 60–69", "Age 70–79", "Age 80+"],
    "Full-time": [41, 11, 3], "Part-time": [22, 17, 6], "Retired": [32, 72, 91]
  },
}

# Verbatim quotes (Tables 4, 5, 6 of the report) ----------------------------
QUOTES_VALUE = [
  "deep personal history - my grandparents moved here almost 100 years ago. My daughter and grandchildren live right around the corner.",
  "I know my neighbors. Its high standards for education, justice, equity, and inclusion.",
  "It's quiet in Belmont even though we are in the middle of everything. I love Belmont!",
  "Safe streets and low crime, can walk to shops and services, access to parks and nature preserves.",
  "I'm a city person, so I value the proximity to Boston while living in a safe, friendly community that is small enough that one feels very connected.",
  "A wonderful town and as a senior, COA guarantees wonderful programs-outstanding.",
]
QUOTES_CONCERN = [
  "I am concerned about the high tax and fiscal problems in the town. The continuing increases in taxes may make the town unaffordable.",
  "Many senior citizens are retired and living on fixed incomes. Every time Belmont raises its taxes, it puts added stress on our ability to survive in Belmont. One must choose between paying for medicines or even food and paying the increased tax burden.",
  "My property taxes on my modest, but perfect home, are now my highest expense, by far, compared to all other expenses. I will retire in the next few months, and these taxes will be very difficult to afford on my fixed income.",
  "We are witnessing some of our peers moving and started to wonder how we'll manage as we get older. We see how physical vulnerability (and financial vulnerability) drives people to make changes and forces moves.",
  "We are quite independent and able to take care of our needs, but as we get older we need a home more adapted to physical limitations. Our current home can't be adapted and we're very concerned there isn't housing for us in Belmont we can afford.",
  "Financial security, rising real estate taxes, physical limitations, changing neighborhood=isolation/loneliness. Care of roads + sidewalks -safety for walking/driving.",
]
QUOTES_BSC = [
  "When I was taking care of my mom whom I moved from NYC to live with me, I found the COA and the newly formed caregiver support group invaluable. The senior center provided many resources that enhanced quality of life. I'm very grateful.",
  "Center should be open on Saturdays and open later during the week. Not all older people want to watch a movie in the afternoon when the sun is showing and I can be outdoors.",
  "I get lonely. I WFH [work from home] 100%. want more inexpensive ways to meet local people. Would love more “third places” Beech st. is good start, but not for people who work",
  "I really don't know much about what goes on there or what age users are. Maybe an annual or biannual open house or some other “introduction” for new/potential members would be helpful.",
  "Making sure that COA / senior center has staff and knowledgeable about senior services - professionally trained gerontologists and social workers.",
  "The BSC needs more quiet spaces for seniors to hang out, chat, read, etc. There is not enough parking space. MORE importantly, senior need to feel that the BSC is an extension to their home where they feel support, community and engagement.",
  "Despite all the great things Beech St [Center] does, it's hard to feel like seniors count when important decisions are made without including COA + other community.",
  "Senior citizens have contributed much to the Belmont community… The town of Belmont currently makes me feel irrelevant and burdensome.",
  "Just treat us with respect. We're part of Belmont too, Belmont is not just about kids. it's about older folks too.",
]

# Curated quote sets for the dashboard carousels (exact verbatim text) -------
DASH_QUOTES = {
  "value": [
    "deep personal history - my grandparents moved here almost 100 years ago. My daughter and grandchildren live right around the corner.",
    "It's quiet in Belmont even though we are in the middle of everything. I love Belmont!",
    "Safe streets and low crime, can walk to shops and services, access to parks and nature preserves.",
    "A wonderful town and as a senior, COA guarantees wonderful programs-outstanding.",
    "I know my neighbors. Its high standards for education, justice, equity, and inclusion.",
    "I like the small-town feel, the fact that I am likely to run into someone I know.",
  ],
  "concern": [
    "I am concerned about the high tax and fiscal problems in the town. The continuing increases in taxes may make the town unaffordable.",
    "Many senior citizens are retired and living on fixed incomes. Every time Belmont raises its taxes, it puts added stress on our ability to survive in Belmont.",
    "My property taxes on my modest, but perfect home, are now my highest expense, by far, compared to all other expenses.",
    "We are quite independent and able to take care of our needs, but as we get older we need a home more adapted to physical limitations. Our current home can't be adapted and we're very concerned there isn't housing for us in Belmont we can afford.",
    "Financial security, rising real estate taxes, physical limitations, changing neighborhood=isolation/loneliness. Care of roads + sidewalks -safety for walking/driving.",
    "Lack of infrastructure maintenance. Unsafe walking conditions especially on Grove St.",
  ],
  "bsc": [
    "When I was taking care of my mom whom I moved from NYC to live with me, I found the COA and the newly formed caregiver support group invaluable.",
    "Center should be open on Saturdays and open later during the week. Not all older people want to watch a movie in the afternoon.",
    "I get lonely. I WFH 100%. want more inexpensive ways to meet local people. Would love more 'third places' — Beech St. is good start, but not for people who work.",
    "I really don't know much about what goes on there or what age users are. Maybe an annual or biannual open house would be helpful.",
    "The BSC needs more quiet spaces for seniors to hang out, chat, read, etc. There is not enough parking space.",
    "Despite all the great things Beech St Center does, it's hard to feel like seniors count when important decisions are made without including COA + other community.",
    "Senior citizens have contributed much to the Belmont community… The town of Belmont currently makes me feel irrelevant and burdensome.",
    "Just treat us with respect. We're part of Belmont too, Belmont is not just about kids. it's about older folks too.",
    "Making sure that COA / senior center has staff knowledgeable about senior services — professionally trained gerontologists and social workers.",
  ],
}

# Six evidence-based recommendations (text derived from report pp. 51–57) ----
RECS = [
  {"icon": "🏠", "title": "Strategic Housing & Financial Security Plan", "priority": "Critical",
   "color": "var(--crimson)",
   "summary": ("Financial insecurity—driven by property taxes and housing costs—is the top concern for "
               "ageing well in Belmont. Review and expand property tax relief beyond the current $2,000 / "
               "25-participant work-off cap, and connect residents with vetted home-repair and modification "
               "providers. Increase education on ADUs, home sharing, and downsizing options so residents can "
               "remain in the community."),
   "bars": [("Need modifications they can't afford", 18), ("Struggled with real estate taxes", 35),
            ("Older homeowners cost-burdened", 37)],
   "actions": ["Expand the senior tax work-off program beyond the current $2,000 cap and 25-participant limit",
               "Create a vetted “handy person” provider list connecting residents with affordable repair contractors",
               "Increase community education about ADU permitting and home-share options",
               "Advocate for income-based property tax deferral mechanisms that reflect Belmont's housing market"],
   "quote": "We need a home more adapted to physical limitations… and we're very concerned there isn't housing for us in Belmont we can afford.",
   "tags": ["Q9", "Q10", "Q11", "Q41"]},

  {"icon": "🚶", "title": "Senior Mobility & Infrastructure Initiative", "priority": "Critical",
   "color": "var(--teal)",
   "summary": ("Walkability is key to independence, yet lack of maintained sidewalks is the single most-cited "
               "transportation barrier across every driving group. Prioritize sidewalk repair and curb cuts in "
               "high-senior-density areas, and expand and promote the BelderBus, volunteer-driver, and "
               "ride-share options. Develop age-friendly walking maps highlighting safe routes, benches, and "
               "rest areas."),
   "bars": [("Non-drivers cite unsafe sidewalks", 52), ("Non-drivers missed a medical appt.", 18),
            ("Unsatisfied with walkability", 19)],
   "actions": ["Conduct a town-wide sidewalk safety audit prioritizing high-density senior neighborhoods",
               "Expand BelderBus service hours and routes; recruit volunteer driver program participants",
               "Install curb cuts, accessible crossings, and rest benches along high-use walking corridors",
               "Develop age-friendly walking maps highlighting safe routes, benches, and resting areas"],
   "quote": "The sidewalks need to be a safety priority for all seniors… It's time to make aging seniors as high a priority as schools.",
   "tags": ["Q13", "Q14", "Q15", "Q16"]},

  {"icon": "📋", "title": "COA Strategic Plan & Programming Redesign", "priority": "High",
   "color": "var(--navy)",
   "summary": ("The Beech Street Center is valued, but most non-participants don't know what it offers. "
               "Formulate a formal COA strategic plan to expand capacity, add evening and weekend hours, and "
               "launch regular lifelong-learning lectures, wellness and technology programming. Consider "
               "satellite programs elsewhere in Belmont to reach new participants."),
   "bars": [("Non-participants unaware of offerings", 69), ("Would attend with better info", 33),
            ("Want guest speakers / lectures", 52)],
   "actions": ["Launch evening and weekend programming — 19% of respondents named this as a participation driver",
               "Mail a postcard to every resident turning 75 explaining BSC services and how to enroll",
               "Host annual or biannual open houses and “newcomer breakfasts” to reduce unfamiliarity",
               "Develop a lifelong learning series with guest lectures, tech skills, and wellness programming"],
   "quote": "I really don't know much about what goes on there… an open house or some other 'introduction' for new members would be helpful.",
   "tags": ["Q30", "Q31", "Q32", "Q33"]},

  {"icon": "🤝", "title": "Caregiver Support Infrastructure", "priority": "High",
   "color": "var(--purple)",
   "summary": ("Two in five respondents are or recently were caregivers, and most found it challenging. "
               "Expand respite through a monthly memory café and supportive day programming, and partner with "
               "the Department of Youth & Families, the public-health nurse and the Town social worker on "
               "lifespan behavioral-health support. Adopt a Dementia Friendly initiative alongside age-friendly "
               "work."),
   "bars": [("Are or recently were caregivers", 41), ("Found caregiving challenging", 57),
            ("Challenged caregivers' social life suffered", 50)],
   "actions": ["Launch a monthly memory café and caregiver support group co-facilitated by a licensed social worker",
               "Partner with Youth and Families Department on lifespan behavioral health programming",
               "Apply for Massachusetts Dementia Friendly Community designation",
               "Create a caregiver case manager position at the COA focused solely on connecting families to resources"],
   "quote": "When I was taking care of my mom… I found the COA and the newly formed caregiver support group invaluable.",
   "tags": ["Q21", "Q25", "Q26", "Q27", "Q29"]},

  {"icon": "📣", "title": "Communication & Civic Inclusion Strategy", "priority": "High",
   "color": "var(--gold)",
   "summary": ("Older residents view being heard as essential to belonging, yet half don't know whom to "
               "contact and a third feel officials overlook them. Integrate Reframing Aging language into Town "
               "communications, launch a Senior Civic Academy, and articulate a “no wrong door” policy for "
               "accessing services. Mail a welcome postcard to residents when they turn 75."),
   "bars": [("Don't know whom to contact", 50), ("Feel officials don't consider them", 31),
            ("45+ yr residents who distrust officials", 43)],
   "actions": ["Implement Reframing Aging language across all Town communications and staff training",
               "Launch a Senior Civic Academy — daytime sessions teaching residents how to engage local policymakers",
               "Establish a “no wrong door” policy so residents can access services regardless of entry point",
               "Update the COA website to clearly state who to contact, for what, and how quickly to expect a response"],
   "quote": "Just treat us with respect. We're part of Belmont too, Belmont is not just about kids. it's about older folks too.",
   "tags": ["Q5", "Q6", "Q19", "Q20"]},

  {"icon": "🌐", "title": "Age-Friendly Community Integration", "priority": "Important",
   "color": "var(--green)",
   "summary": ("Belmont's 60+ population will grow to over 7,250 by 2035. Continue and expand Age-Friendly "
               "Community initiatives so every department, board and partner plans for the demographic shift—"
               "integrating age-friendly principles into planning, zoning, transportation, housing and public "
               "health. Maintain an active Age-Friendly Committee and engage residents of all ages."),
   "bars": [("Of residents 65+ have a disability", 25), ("Want to remain in Belmont", 89),
            ("Older residents projected by 2035 (× of today)", 7)],
   "actions": ["Integrate age-friendly principles into municipal planning, zoning, transportation, and public health",
               "Maintain an active Age-Friendly Committee with cross-departmental representation",
               "Explore satellite BSC programming locations closer to underserved neighborhoods",
               "Develop an older adult discount program with local Belmont businesses"],
   "quote": "If Belmont really is to be a town welcoming to all generations, then it needs to change course.",
   "tags": ["ACS", "Donahue", "Q2"]},
]

# Evidence mini-bars per recommendation (verbatim per spec): (label, width%, display)
# Order matches RECS: Housing, Walkability, BSC Programming, Caregiving, Civic Inclusion, Age-Friendly.
REC_BARS = [
  [("Home maintenance unaffordable", 55, "55%"), ("Older homeowners cost-burdened", 37, "37%"),
   ("Need repairs but can't afford them", 28, "28%")],
  [("Non-drivers cite unsafe sidewalks", 52, "52%"), ("Non-drivers missed medical appts", 18, "18%"),
   ("Age 80+ unsatisfied with walkability", 24, "24%")],
  [("Non-participants unaware of offerings", 69, "69%"), ("Would participate with more info", 42, "42%"),
   ("Want guest speakers / lectures", 52, "52%")],
  [("Currently or recently caregiving", 41, "41%"), ("Challenging caregivers: social life deteriorated", 50, "50%"),
   ("Challenging caregivers: mental health worsened", 39, "39%")],
  [("Don't know who to contact for services", 50, "50%"), ("Disagree officials consider older residents", 31, "31%"),
   ("45+ year residents who distrust officials", 43, "43%")],
  [("Want to remain in Belmont (very/somewhat)", 89, "89%"), ("Have a disability (ACS, age 65+)", 25, "25%"),
   ("Projected older residents by 2035", 100, "7,250")],
]
