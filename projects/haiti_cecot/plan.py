PRON = [('Pélissier', 'Pay-lee-see-ay'), ('Patrick Pélissier', 'Patrick Pay-lee-see-ay'), ('CECOT', 'Seh-kot'), ('Tecoluca', 'Teh-ko-loo-ka'), ('San Vicente', 'San Vee-sen-teh'), ('Croix-des-Bouquets', 'Krwah-day-boo-kay'), ('Port-au-Prince', 'Port-oh-Prince'), ('Viv Ansanm', 'Veev Ahn-sahm'), ('Chérizier', 'Sheh-ree-zee-ay'), ('Mawozo', 'Ma-wo-zo'), ('Cité Soleil', 'See-tay So-lay'), ('Bukele', 'Boo-keh-leh'), ('CACCO', 'Kah-ko'), ('Keiko Fujimori', 'Kay-ko Foo-jee-mo-ree'), ('Enrique Roig', 'En-ree-keh Roy-g'), ('EFE', 'Eh-feh'), ('Barrio', 'Bah-rio')]
PLAN = {}

import os as _os
_IMG = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'img')
def I(n): return n if _os.path.exists(_os.path.join(_IMG, n + '.jpg')) else 'dark'
def PL(img, w=1, **k): return (w, 'plain', dict(img=I(img), **k))
def X(kind, w=1, **k): return (w, kind, k)
def Q(lines, w=1, **k): return (w, 'quote', dict(lines=lines, bgimg='dark', **k))
D = lambda a, b, col='#d9a441': X('dial', items=[(a, b, col)], bgimg='dark')
D2 = lambda a, b, c, d, vs=False: X('dial', items=[(a, b, '#cfcfcf'), (c, d, '#b3302a')], vs=vs, bgimg='dark')
L = lambda head, items: X('list', img='dark', head=head, items=items)
def G(view, cities, main, hl='Haiti', zoom=(1.0, 1.08), w=1): return (w, 'geo', dict(view=view, zoom=zoom, cities=[(c, l, 22, 12) for c, l in cities], main=main, hl=hl))
def C(clip, ss, w=1, tag='', **k): return (w, 'clip', dict(clip=clip + '.mp4', ss=ss, tag=tag, z0=k.pop('z0', 1.0), z1=k.pop('z1', 1.08), **k))
def Z(img, a=1.0, b=1.12, **k): return PL(img, z0=a, z1=b, **k)
VIEWS = {'carib': (-93, -66, 7, 24), 'haiti': (-74.6, -71.4, 17.8, 20.2), 'sv': (-90.3, -87.5, 12.9, 14.6), 'latam': (-96, -62, -16, 24)}
CITIES = {'pap': (-72.34, 18.54), 'cdb': (-72.2, 18.58), 'tecoluca': (-88.78, 13.53), 'ss': (-89.19, 13.69), 'sanjose': (-84.09, 9.93), 'lima': (-77.04, -12.05), 'tegus': (-87.2, 14.07), 'quito': (-78.47, -0.18), 'cite': (-72.37, 18.58)}
ROLL = ['dark']
CAP = (4.5, 5.5)
EXTRA = dict(o2=1.0, o3=0.8, o4=1.2, a0=0.6, a5=0.8, b5=1.2, c7=1.2, d2=1.0, d6=1.0, e3=0.8, e6=1.2, f4=1.2, g4=1.5, h6=1.2, l1=1.0, l2=1.0, l3=3.5)
FP = 'FILE PHOTO'
AUTOTAG = dict(
 ce_ext='CECOT, TECOLUCA · MARCH 2025 (DHS)', ce_block='INSIDE CECOT · 2025 (DHS)', ce_hall='INSIDE CECOT · 2025', ce_backs='CECOT · 2025 (DHS)', ce_walk='CECOT · 2025 (DHS)', ce_walk2='CECOT · 2025 (DHS)', ce_esc='CECOT · 2025 (DHS)', ce_bars='CECOT · 2025 (DHS)', ce_noem='U.S. HOMELAND SECURITY SECRETARY AT CECOT · 2025 (DHS)', ce_offic='CECOT · 2025 (DHS)', cr1='FILE PHOTO · NOT CECOT', tower='FILE PHOTO',
 buk1='NAYIB BUKELE (U.S. STATE DEPT.)', buk_trump='BUKELE AND TRUMP · 2019 (WHITE HOUSE)', buk_pompeo='BUKELE (U.S. STATE DEPT.)', ss_palace='SAN SALVADOR', ss_night='SAN SALVADOR',
 ms_hand='MS-13 MEMBER DEPORTED TO EL SALVADOR (ICE)', ms_ice='MS-13 MEMBER DEPORTED TO EL SALVADOR (ICE)', ms_tag='MS-13 GRAFFITI', msg='MS-13 GRAFFITI', tat='MS-13 TATTOOS (CBP)',
 pap_hill='PORT-AU-PRINCE', pap_city='PORT-AU-PRINCE', pap_street='PORT-AU-PRINCE', pap_cath='PORT-AU-PRINCE CATHEDRAL (BEFORE 2010)', pap_old='DOWNTOWN PORT-AU-PRINCE', pap_st2='DOWNTOWN PORT-AU-PRINCE', pap_st3='HAITI', pap_quake='DOWNTOWN PORT-AU-PRINCE', pap_road='HAITI', pap_ruin='PORT-AU-PRINCE CATHEDRAL AFTER 2010',
 mkt1='HAITI (USAID)', mkt2='MARKET, HAITI', mkt3='PORT-AU-PRINCE', papn1='PORT-AU-PRINCE AT NIGHT · 2024', papn2='PORT-AU-PRINCE AT NIGHT · 2024', valley='HAITI · 2024', bay='HAITI · 2024', aer1='HAITI · 2024', haer='HAITI FROM THE AIR', hmt='NORTHWEST HAITI',
 pal1='THE NATIONAL PALACE AFTER THE 2010 EARTHQUAKE (USAID)', pal2='THE NATIONAL PALACE BEFORE 2010', pal3='PORT-AU-PRINCE FROM ABOVE', hp1='DOWNTOWN PORT-AU-PRINCE', hp2='FILE PHOTO', hp3='FILE PHOTO', w_stade='STADE SYLVIO CATOR · 2010', ap='PORT-AU-PRINCE AIRPORT · 2010 (USAF)', ap2='PORT-AU-PRINCE · 2010 (USAF)',
 hnp1='HAITIAN NATIONAL POLICE (FILE PHOTO)', hnp2='HAITIAN POLICE TRAINING (FILE PHOTO)', mss1='U.S. TROOPS IN HAITI · 2010 (FILE PHOTO)', mss_conf='MULTINATIONAL MISSION MEETING · 2023 (STATE DEPT.)', kenya='KENYAN-LED MISSION, HAITI · 2024 (STATE DEPT.)',
 heli1='U.S. EVACUATION FROM HAITI · 2024 (DSS)', heli2='U.S. EVACUATION FROM HAITI · 2024 (DSS)', dss1='HAITI · MARCH 2024 (DSS)', dss2='HAITI · 2024 (DSS)', dss3='HAITI · 2024 (DSS)', dss4='HAITI · 2024 (DSS)', dss5='HAITI · 2024 (DSS)', dss6='HAITI · 2024 (DSS)', heli3='U.S. MARINES IN HAITI (FILE PHOTO)', heli4='HAITI (FILE PHOTO)', bh='BLACK HAWK (FILE PHOTO)', shields='FILE PHOTO', uscg='U.S. COAST GUARD OFF HAITI', ak1=FP, rifle=FP, ak2=FP,
 lima='LIMA, PERU', crmt='COSTA RICA', cr2='FILE PHOTO', pc_sol='SOLITARY CELL, CECOT (CASA PRESIDENCIAL)', pc_heli='CECOT (CASA PRESIDENCIAL)', pc_cellc='CECOT (CASA PRESIDENCIAL)', pc_corr='CECOT (CASA PRESIDENCIAL)', pc_ext='CECOT (CASA PRESIDENCIAL)', pc_corr2='CECOT (CASA PRESIDENCIAL)', pc_16='CECOT (CASA PRESIDENCIAL)', pc_top='CECOT (CASA PRESIDENCIAL)', pc_rows='CECOT (CASA PRESIDENCIAL)', w_aerial='CECOT FROM THE AIR (CASA PRESIDENCIAL)', w_tour='CECOT (CASA PRESIDENCIAL)', w_sec='CECOT GUARDS (CASA PRESIDENCIAL)', hflag1='', hflag2='', svflag='')
CS = [('sanjose', 'COSTA RICA'), ('lima', 'PERU'), ('tegus', 'HONDURAS'), ('quito', 'ECUADOR'), ('tecoluca', 'CECOT')]
SEGROLL = dict(o=[Z('pc_corr', 1.1, 1.0), Z('pc_heli')], a=[Z('dss3'), Z('bay'), Z('pap_ruin')], b=[Z('pap_st2'), Z('aer1'), Z('pap_road')], c=[Z('pc_corr'), Z('pc_16'), Z('pc_cellc')], d=[Z('pc_corr2'), Z('svflag'), Z('w_tour')], e=[Z('dss5'), Z('heli4'), Z('dss6')], f=[Z('pc_ext'), Z('pc_heli'), Z('pal3', 1.1, 1.0)], g=[Z('w_aerial'), Z('pc_rows'), Z('hmt')], h=[Z('haer', 1.1, 1.0), Z('hmt'), Z('pap_street', 1.1, 1.0)], l=[Z('valley'), Z('haer', 1.1, 1.0), Z('pap_hill', 1.1, 1.0)])
PLAN = {
 'o1': [Z('ce_ext'), Z('ce_hall', 1.12, 1.0), Z('ce_block'), Z('cr1', 1.1, 1.0)],
 'o2': [Z('ce_esc'), Q(['"ONCE YOU ENTER, THERE IS NO HOPE', 'OF EVER SEEING THE *OUTSIDE WORLD AGAIN"'])],
 'o3': [Z('pal1'), D('3 NEW PRISONS', 'HAITI × EL SALVADOR · NOV 20, 2026', '#b3302a')],
 'o4': [Z('dss1'), Z('papn1', 1.1, 1.0), D('4,700+', 'INMATES ESCAPED · MARCH 2024', '#b3302a'), Z('ce_backs')],
 'a0': [X('title', title='SUBSCRIBE', sub='WE WILL FOLLOW THIS STORY', size=150), Z('ce_walk')],
 'ch1': [X('chapter', num=1, title='The Prison That Emptied', bgimg=I('hp1'))],
 'a1': [Z('pap_hill'), D('MARCH 2024', 'PORT-AU-PRINCE', '#d9a441')],
 'a2': [G('haiti', [('pap', 'PORT-AU-PRINCE'), ('cdb', 'CROIX-DES-BOUQUETS')], 'pap'), Z('dss2'), Z('hnp1'), D('~9,000', 'POLICE OFFICERS ON DUTY · WHOLE COUNTRY', '#cfcfcf')],
 'a2b': [Z('ak1'), Q(['VIV ANSANM', '*"LIVING TOGETHER"']), Z('papn2')],
 'a3': [D2('~3,800', 'NATIONAL PENITENTIARY', '98', 'STAYED'), Z('hp1'), D('1,000+', 'ESCAPED · CROIX-DES-BOUQUETS', '#b3302a'), Z('dss4')],
 'a4': [L('WHO WALKED OUT', ['MOST NEVER CONVICTED', 'WAITING FOR TRIAL', 'ACCUSED OF MURDER, KIDNAPPING']), Z('mkt3'), Z('dss5')],
 'a5': [Z('heli1'), Z('pal2'), X('doc', head='MARCH 2024', lines=['AIRPORT ATTACKED', 'POLICE STATIONS BURNED', '*PRIME MINISTER ANNOUNCES RESIGNATION'])],
 'ch2': [X('chapter', num=2, title='A Country Without Cells', bgimg=I('hp3'))],
 'b1': [D('7,557', 'PEOPLE IN HAITI\'S PRISONS · MARCH 2026 (BINUH)', '#cfcfcf'), Z('hp2'), D('83%', 'NEVER TRIED', '#b3302a')],
 'b2': [Z('hp3'), D('300%+', 'OCCUPANCY (BTI 2026)', '#b3302a'), Q(['PRISONERS', '*SLEEP STANDING UP'])],
 'b3': [D('134', 'DEATHS IN HAITIAN PRISONS · 2025 (U.N.)', '#b3302a'), Z('pap_quake'), L('CAUSES (U.N.)', ['NO MEDICAL CARE', 'NOT ENOUGH FOOD', 'NO CLEAN WATER'])],
 'b3b': [Z('dss6'), D('5,700+', 'KILLED OR INJURED · JAN–SEP 2026', '#b3302a'), Z('pap_st3')],
 'b4': [Z('rifle'), D('12,000–20,000', 'VIV ANSANM MEMBERS (CRISIS GROUP EST.)', '#b3302a'), G('haiti', [('pap', 'PORT-AU-PRINCE')], 'pap'), D('~70%', 'OF THE CAPITAL UNDER GANG CONTROL (AP)', '#b3302a')],
 'b5': [D2('TOO MANY', 'ARMED MEN', 'NOWHERE', 'TO HOLD THEM', vs=True), Z('papn2', 1.0, 1.1), Z('pap_old')],
 'ch3': [X('chapter', num=3, title='The Model', bgimg=I('ce_ext'))],
 'c1': [Z('ms_tag'), D('87', 'KILLED IN 3 DAYS · MARCH 2022', '#b3302a'), Z('ss_palace'), X('doc', head='EL SALVADOR · MARCH 2022', lines=['STATE OF EXCEPTION', '*CONSTITUTIONAL RIGHTS SUSPENDED'])],
 'c2': [Z('ms_hand'), D('~1 YEAR', 'TO BUILD', '#cfcfcf'), D('$100M', 'CONSTRUCTION COST', '#d9a441')],
 'c3': [G('sv', [('tecoluca', 'TECOLUCA'), ('ss', 'SAN SALVADOR')], 'tecoluca', hl='El Salvador'), Z('ce_ext', 1.15, 1.0), D('40,000', 'CAPACITY · LARGEST IN LATIN AMERICA', '#b3302a')],
 'c3b': [Z('pc_top'), Q(['2,000 MEN', 'IN *WHITE SHORTS']), Z('pc_rows', 1.1, 1.0)],
 'c4': [L('SECURITY', ['19 GUARD TOWERS', '2 WALLS · 9 M HIGH, 60 CM THICK', '2 ELECTRIFIED FENCES', 'GRAVEL: EVERY STEP HEARD']), Z('w_aerial'), Z('tower'), Z('pc_ext')],
 'c5': [Z('ce_block', 1.0, 1.15), D('~156', 'MEN PER CELL ON AVERAGE', '#b3302a'), Z('cr1'), L('EACH CELL', ['4-LEVEL STEEL BUNKS', 'NO MATTRESSES', '2 TOILETS', 'LIGHTS ON 24/7'])],
 'c5b': [D2('600', 'SOLDIERS', '250', 'POLICE'), Z('w_sec'), Z('pc_sol', 1.0, 1.15)],
 'c6': [Z('ce_esc'), L('RULES', ['WHITE UNIFORMS', 'HEADS SHAVED', '~30 MIN OUTSIDE THE CELL', 'NO VISITS · NO CALLS']), Z('ce_noem'), Q(['NO SPOONS.', 'THEY COULD BECOME *WEAPONS'])],
 'c7': [Q(['"THEY WILL NEVER RETURN', 'TO THEIR *COMMUNITIES"']), Z('ce_walk')],
 'ch4': [X('chapter', num=4, title='The Numbers', bgimg=I('ss_night'))],
 'd1': [D('100+', 'MURDERS PER 100,000 · 2015', '#b3302a'), Z('ms_ice'), Z('msg')],
 'd2': [D('1.3', 'MURDERS PER 100,000 · 2025 (GOVERNMENT)', '#d9a441'), Z('ss_palace', 1.1, 1.0)],
 'd3': [Z('buk1'), D('80–90%', 'BUKELE APPROVAL (REPORTED)', '#d9a441'), Z('hflag2')],
 'd4': [D('93,000+', 'ARRESTED · MAR 2022–SEP 2026 (EFE)', '#b3302a'), Z('ce_hall', 1.0, 1.15), D('~2%', 'OF THE POPULATION BEHIND BARS (EST.)', '#b3302a'), Z('tat')],
 'd5': [D('470+', 'DEATHS IN STATE CUSTODY (AMNESTY)', '#b3302a'), L('CRITICS DOCUMENT', ['MASS TRIALS', 'DETENTION WITHOUT EVIDENCE', 'ABUSE OF DEPORTEES (2025)']), Z('ce_noem'), Z('buk_trump'), X('doc', head='GOVERNMENT OF EL SALVADOR', lines=['*DENIES ABUSE'])],
 'd6': [Q(['HOW MUCH IS THE PRISON?', 'HOW MUCH IS *EVERYTHING ELSE?']), Z('ce_backs')],
 'ch5': [X('chapter', num=5, title="Bukele's Soldiers", bgimg=I('bh'))],
 'e1': [D('JAN 2025', 'FIRST SALVADORANS ARRIVE IN HAITI', '#cfcfcf'), Z('kenya'), Z('mss_conf')],
 'e2': [G('haiti', [('cdb', 'CROIX-DES-BOUQUETS'), ('pap', 'PORT-AU-PRINCE')], 'cdb'), D('OCT 18, 2026', 'FOUR TECHNICIANS DISAPPEAR', '#b3302a'), Z('dss2', 1.1, 1.0), Z('valley')],
 'e3': [Z('buk_pompeo'), Q(['"I WILL *FINISH THEM"', 'BUKELE TO HAITI\'S GANGS (PARAPHRASED)'])],
 'e4': [D('2,000–2,500', 'SALVADORAN SOLDIERS IN HAITI', '#b3302a'), Z('bh'), Z('heli3'), L('BROUGHT IN', ['BLACK HAWKS', 'ARMORED VEHICLES', 'DRONES'])],
 'e4b': [D('NOV 5', 'BOSTON GANG LEADER KILLED BY A DRONE (REPORTED)', '#b3302a'), Z('aer1'), Z('shields')],
 'e5': [Z('pal3'), D('NOV 8', '400 MAWOZO LEADER\'S HOUSE DESTROYED', '#b3302a'), Z('w_stade'), D('NOV 12', 'BASE INSIDE THE NATIONAL STADIUM', '#d9a441')],
 'e6': [Q(['THE FOUR TECHNICIANS:', '*STILL NOT CONFIRMED']), Z('heli2'), D('2+', 'SALVADORAN SOLDIERS KILLED IN A CAMP EXPLOSION', '#cfcfcf')],
 'ch6': [X('chapter', num=6, title='The Deal', bgimg=I('ce_walk'))],
 'f1': [D('NOV 17, 2026', "HAITI'S JUSTICE MINISTER INSIDE CECOT", '#b3302a'), Z('pc_corr2'), Z('w_tour')],
 'f2': [X('doc', head='NOV 20, 2026 · HAITI', lines=['3 NEW PRISONS', 'SALVADORAN + HAITIAN COMPANIES', '*FIRST ONE: "EXPEDITED"']), Z('pal1', 1.1, 1.0), Z('hflag1')],
 'f3': [L('NOT MADE PUBLIC', ['COST', 'WHO PAYS', 'LOCATION', 'CAPACITY', 'WHO RUNS THEM']), Z('ap2'), Z('pap_city')],
 'f4': [D2('REFORM', 'THE OLD MODEL', 'TECOLUCA', 'THE NEW ONE', vs=True), Z('ce_ext', 1.0, 1.15), Z('pc_16')],
 'ch7': [X('chapter', num=7, title='The Copies', bgimg=I('crmt'))],
 'g1': [D('16+', 'MEGA-PRISON PROJECTS IN 10 COUNTRIES (INSIGHT CRIME)', '#b3302a'), G('latam', CS, 'tecoluca', hl='El Salvador')],
 'g2': [Z('crmt'), D('CACCO', 'COSTA RICA · OPENED OCT 2026', '#b3302a'), L('CACCO', ['5 MODULES', '~5,100 PRISONERS', '9 MONTHS · ~$35M', 'BUILT WITH EL SALVADOR\'S HELP']), Z('cr2')],
 'g3': [Z('lima'), L('VISITED CECOT', ["COSTA RICA'S PRESIDENT · OCT", "PERU'S PRESIDENT · OCT", "CHILE'S PRESIDENT-ELECT · JAN"]), D2('15,000', 'ECUADOR (PLANNED)', '20,000', 'HONDURAS (ANNOUNCED)'), Z('svflag')],
 'g4': [Q(['CECOT IS NOW', 'AN *EXPORT']), Z('ce_walk2', 1.1, 1.0)],
 'ch8': [X('chapter', num=8, title='Can It Work in Haiti?', bgimg=I('haer'))],
 'h1': [Z('pap_street')],
 'h1b': [Z('msg', 1.1, 1.0), Z('ak2'), Z('uscg'), Z('dss3')],
 'h2': [D2('EL SALVADOR', 'STREETS FIRST, THEN THE PRISON', 'HAITI', 'GANGS STILL HOLD THE CAPITAL'), Z('papn1', 1.1, 1.0), Q(['A PRISON ONLY WORKS', 'IF SOMEONE CAN *BRING PRISONERS TO IT'])],
 'h3': [Z('buk1', 1.1, 1.0), D2('EL SALVADOR', 'MONEY · ARMY · SUPERMAJORITY', 'HAITI', 'INTERIM GOVERNMENT'), Z('pal2', 1.1, 1.0)],
 'h4': [D('83%', 'OF PRISONERS STILL WAITING FOR TRIAL', '#b3302a'), Q(['"LOTS OF INNOCENT PEOPLE', 'COULD GET *CAUGHT UP"', '— ENRIQUE ROIG, FORMER U.S. STATE DEPT.']), Z('hp2')],
 'h5': [Z('mkt1'), L('SUPPORTERS SAY HAITI TRIED', ['PEACEKEEPERS', 'POLICE MISSIONS', 'TALKS']), Z('mkt2')],
 'h6': [Z('hp1'), D2('<4,000', 'EMPTIED IN ONE NIGHT · 2024', 'TENS OF THOUSANDS', 'CECOT · NO ESCAPES'), Z('ce_block')],
 'l1': [Q(['A CECOT FOR HAITI?', 'OR ANOTHER PRISON THE GANGS *OPEN FROM OUTSIDE?']), Z('papn2')],
 'l2': [X('title', title='WHAT DO YOU THINK?', sub='TELL US IN THE COMMENTS', size=120), Z('hflag2', 1.1, 1.0)],
 'l3': [Z('ce_hall', 1.0, 1.1), X('title', title='INSIDE CECOT', sub='WATCH NEXT', size=140)],
}
MUSIC = [('o1', 'Interloper', 0.22), ('ch1', 'Investigations', 0.20), ('ch2', 'Lightless Dawn', 0.20), ('ch3', 'Long Note Four', 0.20), ('ch4', 'Darkling', 0.20), ('ch5', 'Hitman', 0.18), ('ch6', 'Night Vigil', 0.20), ('ch7', 'Crypto', 0.18), ('ch8', 'Echoes of Time v2', 0.20)]
