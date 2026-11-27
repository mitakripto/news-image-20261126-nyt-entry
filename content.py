# ---------------------------------------------------------------------
# Content v5: 45 stories of Thursday 26 November 2026.
# 3 heroes + 12 cards + 30 briefs.  Facts condensed, never invented.
#
# v5 drops every story the field's date checks date to Wednesday or
# earlier (tariff announcement, Ras Tanura reports, Cairo tanker fire,
# FCC clearance, UK energy cap, Huang return, Nasdaq slide, Tiangong
# astronaut, Bangladesh wage rise) and promotes five clean briefs to
# cards.  The exclusions are named in the page's date-check box.
# ---------------------------------------------------------------------

HERO_LEAD = {
    "kicker": "NEW YORK  ·  THANKSGIVING",
    "headline": "Nor’easter Postpones Macy’s 100th Parade to Saturday",
    "deck": ("60 M.P.H. Gusts Ground the Giant Balloons on "
             "Thanksgiving Morning — a First in the Parade’s "
             "Hundred Years"),
    "byline": "By THE WORLD IN ONE PAGE STAFF",
    "cols": [
        ("NEW YORK — The 100th Macy’s Thanksgiving Day Parade was "
         "postponed on Thursday, for the first time in its history, "
         "as a nor’easter bore down on the city with 60-mile-an-hour "
         "gusts."),
        ("The parade’s giant balloons cannot fly safely in high "
         "winds, and a high-wind warning was in force across New "
         "York. Organisers moved the march to Saturday, when the "
         "storm should have passed."),
        ("The parade is the centrepiece of Thanksgiving morning in "
         "America, watched by millions in the street and on "
         "television. Its loss leaves the holiday without its "
         "century-old ritual."),
    ],
}

HERO_RAIL = {
    "kicker": "BRUSSELS  ·  SUMMIT",
    "headline": "EU Leaders Meet Over Long-Term Budget",
    "body": ("BRUSSELS — E.U. leaders met on Thursday over the "
             "bloc’s next long-term budget, worth up to €2 trillion, "
             "and a €45bn loan for Ukraine. Denmark’s prime minister "
             "said the leaders were far apart; Chancellor Merz "
             "rejected new joint debt."),
    "pull": "“Leaders are far apart.”",
}

HERO_BAND = {
    "headline": "Russian Missiles Strike Kyiv and Grain Ships Near Odesa",
    "deck": ("KYIV, Ukraine — Russian missiles struck the capital "
             "and two grain ships near Odesa on Thursday; five "
             "people were killed in Zaporizhzhia."),
}

CARDS = [
    ("MIDDLE EAST", "U.S. Tells Citizens to Leave Iran as War Fears Grow",
     "The Virtual Embassy warns hostilities could escalate fast; "
     "Israel's army says it can strike Iran alone; reports tell of "
     "Hormuz mines."),
    ("MIDDLE EAST", "Israeli Strikes in Gaza Kill Hamas Security Chief",
     "At least 16 killed across Gaza in a day, incl. officials "
     "Mohammed Abu al-Ouf and Khaled Abu Nada; a third straight night "
     "of attacks."),
    ("AFRICA", "DR Congo Ebola Cases Pass 12,000",
     "The worst outbreak on record; fighting in the east displaces "
     "health workers; Qatar lifts its Ebola travel limits on Uganda."),
    ("ASIA", "Huawei Found Guilty of Stealing U.S. Trade Secrets",
     "A Brooklyn jury finds Huawei guilty on 10 of 12 counts incl. "
     "bank fraud and conspiracy to steal secrets; acquitted of "
     "racketeering."),
    ("MIDDLE EAST", "Judges Suggest Dropping Top Netanyahu Charge",
     "Judges urge prosecutors to rethink the bribery and fraud cases; "
     "Netanyahu says the trial has fallen apart and demands it end."),
    ("ASIA", "Kim Jong Un Vows More Nuclear Weapons",
     "Touring nuclear production sites, Kim calls deploying tactical "
     "nuclear weapons an “important and urgent task.”"),
    ("EUROPE", "Spain Votes Sunday, With the Right Favored",
     "Spaniards vote on Sunday in a national election, with the "
     "right favoured to win."),
    ("ASIA", "Bank of Korea Raises Rate to 3.25%",
     "The Bank of Korea raised its benchmark interest rate to "
     "3.25 percent on Thursday."),
    ("ASIA", "Hong Kong Marks Year Since Fire Killed 168",
     "Hong Kong marked one year since the fire that killed "
     "168 people."),
    ("EUROPE", "Leaked Data Show Russia Lost Nearly 500,000 Troops",
     "Leaked data put Russia’s troop losses at nearly 500,000."),
    ("OCEANIA", "Australia and Solomon Islands Sign Security Treaty",
     "Australia and the Solomon Islands signed a security treaty "
     "on Thursday."),
    ("ASIA", "Indonesia Gold Mine Flood Kills at Least 13",
     "A flood at an Indonesian gold mine killed at least "
     "13 people."),
]

BRIEFS = [
    ("ASIA", "China Investigates Shanghai Party Chief"),
    ("SCIENCE", "New Images Show Crater From NASA Asteroid Impact"),
    ("N. AMERICA", "Pig-Kidney Patient Marks One Year Off Dialysis"),
    ("N. AMERICA", "King Tides and Storms Flood California Coast"),
    ("EUROPE", "UK Net Migration Falls to 77,000"),
    ("EUROPE", "UK-EU Treaties Published With 10-Year Exit Clause"),
    ("AFRICA", "UK Sends Convicted Refugee to Eswatini"),
    ("AFRICA", "Drone Attacks Kill at Least 15 in Sudan’s Blue Nile"),
    ("ASIA", "Nepal Begins Declaring Missing Flood Victims Dead"),
    ("AFRICA", "Court Throws Out Report Behind Ramaphosa Push"),
    ("EUROPE", "Nearly 2,000 Migrants Reach Canary Islands in a Day"),
    ("AFRICA", "UN Warns Aid Cuts May Raise HIV Infections"),
    ("ASIA", "Fire at Bangkok Oil Refinery Injures Seven"),
    ("MIDDLE EAST", "Iraq Court Backs Federal Control of Kurdistan Oil"),
    ("EUROPE", "Poundland Collapses Into Administration"),
    ("EUROPE", "Norse Atlantic Airways Suspends All Flights"),
    ("N. AMERICA", "Kilmar Abrego Garcia Leaves U.S. for Spain"),
    ("EUROPE", "Greek Workers Strike Over Living Costs"),
    ("AFRICA", "Famine Risk Falls in Baidoa, but Hunger Persists"),
    ("S. AMERICA", "Brazil Withdraws Ambassador to Argentina"),
    ("N. AMERICA", "U.S. Army Destroys Iowa Lead Azide Stockpile"),
    ("S. AMERICA", "Colombian Police Free 76 Supermarket Hostages"),
    ("OCEANIA", "Australia Projected to Miss 2035 Emissions Target"),
    ("MIDDLE EAST", "ISIL Suicide Attack Kills Two in Northeast Syria"),
    ("AFRICA", "Court Gives Africa Cup Title Back to Senegal"),
    ("EUROPE", "Duran Duran Guitarist Andy Taylor Dies at 65"),
    ("MIDDLE EAST", "Rare Lakes Found Beneath the Red Sea"),
    ("ASIA", "Hasina Return Dispute Between India and Bangladesh"),
    ("OCEANIA", "Flinders Island Fire Destroys at Least Six Homes"),
    ("AFRICA", "Nigeria Seizes $220 Million of Methamphetamine"),
]

# Wednesday's (and older) news, named on the page as left out.
DATE_CHECK = (
    "Wednesday’s news, not Thursday’s: the U.S. tariff announcement "
    "· the Ras Tanura strike reports · the Cairo tanker fire · the "
    "Shenzhou-24 docking · the FCC satellite clearance · the UK "
    "energy price cap · Jensen Huang’s return to Nvidia · the "
    "Bangladesh wage rise · Wednesday’s Nasdaq slide · the Hormuz "
    "tanker mines · Asian shares’ tumble · U.S. GDP at 4.3% · the "
    "WHO Ebola withdrawal from DR Congo")
