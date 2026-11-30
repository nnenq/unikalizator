PRON = [('Federico Gómez Carrasco', 'Feh-deh-ree-ko Go-mes Kah-rahs-ko'), ('Carrasco', 'Kah-rahs-ko'), ('Nuevo Laredo', 'Nweh-vo La-ray-do'), ('Guadalajara', 'Gwah-dah-lah-hah-rah'), ('El Señor', 'El Sen-yor'), ('El Viejo', 'El Vyeh-ho'), ('corridos', 'ko-ree-dos'), ('Ignacio Cuevas', 'Eeg-nah-syo Kweh-vas'), ('Cuevas', 'Kweh-vas'), ('Rudolfo Domínguez', 'Roo-dol-fo Do-meen-ges'), ('Domínguez', 'Do-meen-ges'), ('Beseda', 'Beh-say-da'), ('Estelle', 'Es-tel'), ('Briscoe', 'Bris-ko'), ("O'Brien", 'Oh-Bry-en'), ('Novella', 'No-vel-la'), ('Diego Luna', 'Dee-ay-go Loo-na')]
PLAN = {}

import os as _os
_IMG = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'img')
def I(n): return n if _os.path.exists(_os.path.join(_IMG, n + '.jpg')) else 'dark'
def PL(img, w=1, **k): return (w, 'plain', dict(img=I(img), **k))
def X(kind, w=1, **k): return (w, kind, k)
def S3(kind, w=1, **k): return (w, kind, k)
def Q(lines, w=1, **k): return (w, 'quote', dict(lines=lines, bgimg='dark', **k))
D = lambda a, b, col='#d9a441': X('dial', items=[(a, b, col)], bgimg='dark')
D2 = lambda a, b, c, d, vs=False: X('dial', items=[(a, b, '#cfcfcf'), (c, d, '#b3302a')], vs=vs, bgimg='dark')
L = lambda head, items: X('list', img='dark', head=head, items=items)
def G(view, cities, main, hl='Mexico', zoom=(1.0, 1.08), w=1): return (w, 'geo', dict(view=view, zoom=zoom, cities=[(c, l, 22, 12) for c, l in cities], main=main, hl=hl))
def Z(img, a=1.0, b=1.12, **k): return PL(img, z0=a, z1=b, **k)
SJ, CJ, IA, DC, NX = 'src_gov.archives.arc.567645', 'src_gov.archives.arc.567612', 'src_gov.archives.arc.567627', 'src_202882_Design_for_Correction', 'src_gov.archives.arc.48638'
CT = {SJ: 'FILE FOOTAGE · U.S. PRISON, c. 1970 (NARA)', CJ: 'FILE FOOTAGE · c. 1970 (NARA)', IA: 'FILE FOOTAGE · c. 1970 (NARA)', DC: 'FILE FOOTAGE · U.S. PRISON, 1960s', NX: 'PRESIDENT NIXON · 1973 (NARA)'}
def C(clip, ss, w=1, tag=None, **k): return (w, 'clip', dict(clip=clip + '.mp4', ss=ss, tag=CT[clip] if tag is None else tag, z0=k.pop('z0', 1.0), z1=k.pop('z1', 1.08), **k))
VIEWS = {'border': (-108, -94, 18, 33), 'texas': (-104.5, -93, 25.5, 34.5)}
CITIES = {'sa': (-98.49, 29.42), 'nl': (-99.51, 27.48), 'gdl': (-103.35, 20.67), 'hv': (-95.55, 30.72), 'austin': (-97.74, 30.27), 'laredo': (-99.5, 27.53), 'houston': (-95.37, 29.76)}
ROLL = ['dark']
CAP = (4.5, 5.5)
EXTRA = dict(o2=0.6, o3=0.8, o4=1.2, a0=0.6, a5=1.0, b5=1.2, c3=1.0, d5=1.0, e7=1.0, f5=1.2, g3=1.0, g7=1.5, h3=1.0, h6=1.2, l1=1.0, l2=3.5)
FP = 'FILE PHOTO'
AUTOTAG = dict(w_front='THE WALLS UNIT, HUNTSVILLE', w_marker='THE WALLS, HUNTSVILLE', w_wallbw='THE WALLS UNIT', w_bldbw='THE WALLS UNIT', w_tower='THE WALLS UNIT', w_chain='HUNTSVILLE, TEXAS', w_front2='THE WALLS UNIT', w_brick='THE WALLS, HUNTSVILLE', w_tower2='THE WALLS UNIT',
 m_chair='"OLD SPARKY" · TEXAS PRISON MUSEUM', m_straps='TEXAS PRISON MUSEUM', m_hall=FP, m_dark=FP, h_road='NEAR HUNTSVILLE, TEXAS', h_lake='HUNTSVILLE, TEXAS',
 nl_street='NUEVO LAREDO', nl_cantina='NUEVO LAREDO', nl_old='NUEVO LAREDO (ARCHIVE)', nl_arch='NUEVO LAREDO', lb_night='LAREDO, TEXAS (CBP)', lb_old='RIO GRANDE BRIDGE, LAREDO (ARCHIVE)', lb_aer='LAREDO BORDER CROSSING (CBP)',
 sa_tower='SAN ANTONIO · 1971', sa_mission='SAN ANTONIO · 1970s', sa_lone='SAN ANTONIO · 1975', sa_70s='SAN ANTONIO · 1975', r_badge='TEXAS RANGER BADGE', r_guns=FP, hr_bricks='HEROIN (FILE PHOTO)', hr_pack='HEROIN (FILE PHOTO)', hr_syr=FP, hr_bottle=FP,
 lb_shelf=FP, lb_bw=FP, lb_bw2=FP, lb_shelf2=FP, cl_old=FP, cl_board=FP, cl_old2=FP, fh_truck=FP, fh_man=FP, cap_bw='TEXAS STATE CAPITOL', cap='TEXAS STATE CAPITOL', ac_bw='ARMORED CAR (FILE PHOTO)', ac_grey='ARMORED CAR (FILE PHOTO)',
 rg_bridge='RIO GRANDE BRIDGE, LAREDO (ARCHIVE)', rg_aer='THE RIO GRANDE', rg_flag='THE RIO GRANDE (CBP)', chapel=FP, hwy='TEXAS', rev1='.357 REVOLVER (FILE PHOTO)', rev2='REVOLVER (FILE PHOTO)', pistols=FP, peach=FP, cans=FP, pr_aer='ELLIS UNIT, TEXAS', pr_corr=FP, pr_tun=FP, wt1='WALKIE-TALKIES, 1970s (FILE PHOTO)', wt2='WALKIE-TALKIES, 1970s (FILE PHOTO)')
SEGROLL = dict(o=[Z('w_tower2'), Z('lb_night'), Z('lb_aer'), Z('h_road')], a=[Z('nl_arch'), Z('sa_mission'), Z('rg_aer')], b=[Z('w_brick'), C(DC, 1060), Z('pr_aer')], c=[Z('cans', 1.1, 1.0), Z('pistols'), Z('hr_syr')], d=[Z('lb_bw2'), Z('lb_shelf2'), C(IA, 400)], e=[Z('h_lake'), Z('w_chain'), C(SJ, 440), Z('h_road', 1.1, 1.0)], f=[Z('lb_shelf2', 1.1, 1.0), C(CJ, 186), Z('cl_old')], g=[C(SJ, 70, z0=1.1, z1=1.0), Z('hwy'), C(DC, 943, z0=1.1, z1=1.0), Z('pr_aer', 1.1, 1.0), Z('m_hall', 1.1, 1.0), C(SJ, 427, z0=1.0, z1=1.1)], h=[Z('h_lake', 1.1, 1.0), Z('lb_old'), Z('sa_mission', 1.1, 1.0), Z('sa_70s', 1.1, 1.0)], l=[Z('w_front2', 1.1, 1.0), Z('lb_aer', 1.1, 1.0), Z('w_chain', 1.1, 1.0)])
PLAN = {
 'o1': [Z('w_wallbw'), S3('ramp', phase='plan', cap='AUGUST 3, 1974', sub='THE WALLS UNIT · HUNTSVILLE, TEXAS')],
 'o2': [Z('cl_board'), Z('lb_shelf'), S3('taco', phase='build', cap='CHALKBOARDS + LAW BOOKS'), Z('w_bldbw', 1.1, 1.0)],
 'o3': [Z('r_badge'), Z('fh_truck')],
 'o4': [Z('hr_bricks'), D('11 DAYS', 'HUNTSVILLE · JULY 24 – AUGUST 3, 1974', '#b3302a'), C(DC, 1021), Z('w_front')],
 'a0': [X('title', title='SUBSCRIBE', sub='PRISONS, GANGS AND CARTELS OF THE AMERICAS', size=150), C(SJ, 427)],
 'ch1': [X('chapter', num=1, title='El Señor', bgimg=I('nl_old'))],
 'a1': [Z('sa_tower'), G('texas', [('sa', 'SAN ANTONIO'), ('nl', 'NUEVO LAREDO')], 'sa', hl='United States of America'), Z('sa_70s')],
 'a2': [Z('nl_street'), G('border', [('nl', 'NUEVO LAREDO'), ('gdl', 'GUADALAJARA'), ('sa', 'SAN ANTONIO')], 'nl'), Z('rg_bridge'), Z('hr_pack')],
 'a3': [Q(['"EL SEÑOR"', 'THE *MAN']), Z('nl_cantina'), D('47', 'KILLINGS HE WAS SUSPECTED OF (SOME ACCOUNTS)', '#b3302a'), Z('nl_old', 1.1, 1.0)],
 'a4': [D('SEPT 1972', 'ARRESTED IN GUADALAJARA', '#cfcfcf'), Z('hr_bottle'), D('200+ LB', 'OF HEROIN (REPORTED)', '#d9a441'), Q(['DECEMBER 1972:', 'OUT IN A *LAUNDRY TRUCK'])],
 'a5': [Z('sa_lone'), D('JULY 1973', 'SAN ANTONIO · SHOT 4 TIMES', '#b3302a'), C(CJ, 825), D('LIFE', 'ATTEMPTED MURDER OF A POLICE OFFICER', '#cfcfcf')],
 'ch2': [X('chapter', num=2, title='The Walls', bgimg=I('w_bldbw'))],
 'b1': [Z('w_front'), D('1849', 'THE OLDEST STATE PRISON IN TEXAS', '#d9a441'), Z('w_brick', 1.1, 1.0)],
 'b2': [C(DC, 37), D('~1,900', 'INMATES · 1974', '#cfcfcf'), Z('w_bldbw')],
 'b3': [Z('chapel'), C(SJ, 790), L('CARRASCO', ['CHAPEL PORTER', 'FREE TO MOVE AROUND'])],
 'b4': [C(SJ, 670), L('HIS MEN', ['IGNACIO CUEVAS · DINING HALL', 'RUDOLFO "RUDY" DOMÍNGUEZ']), C(DC, 921)],
 'b5': [S3('walls', cap='THE EDUCATION BUILDING', sub='LIBRARY ON THE 3RD FLOOR'), C(DC, 1053), S3('ramp', phase='plan', cap='A RAMP WITH FOUR TURNS')],
 'ch3': [X('chapter', num=3, title='Ham and Peaches', bgimg=I('cans'))],
 'c1': [Z('w_tower2'), C(DC, 61), Q(['PISTOLS AND', '*HUNDREDS OF ROUNDS'])],
 'c2': [Z('rev1'), Z('peach'), L('TEXAS PRISON MUSEUM', ['A REVOLVER IN A HOLLOWED-OUT HAM', 'TWO MORE IN PACKAGES OF MEAT', 'BULLETS IN A CAN OF PEACHES']), C(SJ, 637), Z('rev2')],
 'c3': [L('OTHER ACCOUNTS', ['GUNS IN A CAN OF HAM', 'A BRIBED PRISON WORKER']), Z('r_guns'), Q(['THE SAME METHOD', 'AS IN *MEXICO: BRIBES'])],
 'ch4': [X('chapter', num=4, title="One O'Clock", bgimg=I('w_tower'))],
 'd1': [D('1:00 P.M.', 'WEDNESDAY, JULY 24, 1974', '#b3302a'), C(SJ, 70)],
 'd2': [S3('walls', hl='THE LIBRARY · 3RD FLOOR', v=3), C(DC, 943), Z('pr_corr')],
 'd3': [Z('lb_bw'), Q(['"STOP RIGHT THERE,', 'OR I WILL *KILL YOU!"']), Z('m_hall')],
 'd4': [D('56', 'INMATES LET GO', '#cfcfcf'), L('HOSTAGES', ['11 PRISON EMPLOYEES', '7 WOMEN, 4 MEN', 'TEACHERS · LIBRARIANS · PRINCIPAL', '+ 4 INMATES']), C(IA, 395), Z('cl_old')],
 'd5': [L('AMONG THE HOSTAGES', ['JULIA STANDLEY · LIBRARIAN', 'YVONNE BESEDA · TEACHER', 'FATHER JOSEPH O\'BRIEN · CHAPLAIN (VOLUNTEERED)']), Z('chapel', 1.12, 1.0), C(CJ, 106)],
 'ch5': [X('chapter', num=5, title='Eleven Days', bgimg=I('w_front2'))],
 'e1': [C(DC, 960), D('1,900', 'INMATES LOCKED IN THEIR CELLS', '#cfcfcf')],
 'e2': [Z('w_marker'), L('IN HUNTSVILLE', ['FBI', 'TEXAS RANGERS', 'NATIONAL PRESS']), C(NX, 245), Q(['THE SIEGE PUSHED *WATERGATE', 'OFF THE FRONT PAGE'])],
 'e3': [L('DEMANDS', ['TAILORED SUITS', 'DRESS SHOES', 'TOOTHPASTE · COLOGNE', 'WALKIE-TALKIES', 'VESTS AND HELMETS']), Z('wt1'), Z('wt2')],
 'e4': [D('~$1,300', 'OF SUITS AND SHOES', '#d9a441'), Q(['HELMETS LIKE', '*WELDERS\' MASKS'])],
 'e5': [Z('cap_bw'), Z('ac_bw'), S3('ramp', phase='plan', cap='AN ARMORED CAR', sub='IN THE PRISON COURTYARD', v=2), Q(['NO PRISONER RELEASED', 'IN EXCHANGE FOR *HOSTAGES'])],
 'e6': [L('GETTING OUT', ['A HEART ATTACK', 'A FAKED HEART ATTACK', 'A DIVE THROUGH A GLASS DOOR']), C(SJ, 806), Z('m_dark')],
 'e7': [Q(['NO REAL PLAN.', 'HE WAS *STALLING']), C(SJ, 427, z0=1.12, z1=1.0)],
 'ch6': [X('chapter', num=6, title='The Trojan Taco', bgimg=I('lb_shelf'))],
 'f1': [Z('cl_old2')],
 'f2': [C(IA, 415), S3('taco', phase='build', cap='CHALKBOARDS, TAPED TOGETHER', v=1), Z('lb_bw2'), D('~700 LB', 'OF LAW BOOKS (TEXAS PRISON MUSEUM)', '#d9a441')],
 'f3': [S3('taco', phase='labels', cap='THE TROJAN TACO', sub='SCHEMATIC RECONSTRUCTION'), Q(['THE PRESS CALLED IT', 'THE *TROJAN TACO'])],
 'f4': [L('INSIDE, HANDCUFFED', ['JULIA STANDLEY', 'YVONNE BESEDA', 'NOVELLA POLLARD', 'FATHER JOSEPH O\'BRIEN']), S3('taco', phase='labels', cap='4 INSIDE · 8 OUTSIDE', v=2), S3('ramp', phase='plan', cap='DOWN THE RAMP', sub='TO THE ARMORED CAR', v=1), Z('ac_bw', 1.1, 1.0)],
 'f5': [Q(['IT WOULD *NEVER', 'REACH THE CAR'])],
 'ch7': [X('chapter', num=7, title='The Ramp', bgimg=I('m_dark'))],
 'g1': [D('SAT. AUGUST 3', 'NIGHT', '#b3302a'), S3('ramp', phase='ambush', cap='THE LAST TURN', sub='THE SHIELD JAMS AGAINST THE RAIL')],
 'g2': [Z('fh_truck', 1.1, 1.0), S3('ramp', phase='ambush', cap='HIGH-PRESSURE HOSES', v=3)],
 'g3': [Q(['ONE HOSE', '*BURST']), Z('pr_tun')],
 'g4': [L('INSIDE THE SHIELD', ['YVONNE BESEDA · SHOT', 'JULIA STANDLEY · SHOT', 'FATHER O\'BRIEN · WOUNDED', 'NOVELLA POLLARD · SURVIVED']), Z('pr_corr', 1.1, 1.0)],
 'g5': [Z('r_badge', 1.1, 1.0), L('RETURNING FIRE', ['FBI AGENT HIT · VEST STOPPED IT', '2 RANGER CAPTAINS HIT · VESTS']), Z('fh_man', 1.1, 1.0)],
 'g6': [D2('CARRASCO', 'DEAD · OFFICIALS: SELF-INFLICTED', 'DOMÍNGUEZ', 'KILLED BY OFFICERS'), D('9:50 P.M.', 'LAST SHOTS', '#b3302a'), Z('w_tower2', 1.1, 1.0)],
 'g7': [D2('2', 'HOSTAGES KILLED', 'ALL OTHERS', 'SURVIVED'), Q(['"IT IS A *MIRACLE', 'ALL THE REST LIVED"', '— CAL THOMAS, REPORTER'])],
 'ch8': [X('chapter', num=8, title='After the Walls', bgimg=I('w_front'))],
 'h1': [C(NX, 62), D('AUG 8, 1974', 'NIXON ANNOUNCES HIS RESIGNATION', '#cfcfcf'), Z('w_wallbw', 1.1, 1.0)],
 'h2': [D('MAY 1975', 'CUEVAS SENTENCED TO DEATH', '#b3302a'), C(CJ, 318), Z('m_straps', 1.1, 1.0), D('MAY 23, 1991', 'EXECUTED INSIDE THE WALLS', '#b3302a')],
 'h3': [Q(['"I\'M GOING TO A BEAUTIFUL PLACE.', 'O.K., WARDEN, *ROLL \'EM."'])],
 'h4': [D('1999', 'THE STANDLEY-BESEDA EDUCATION BUILDING', '#d9a441'), Z('w_front2')],
 'h5': [Z('rg_flag'), Q(['CORRIDOS ARE STILL SUNG', 'ABOUT *EL SEÑOR']), D('"ELEVEN DAYS"', 'FILMED IN HUNTSVILLE · 2025', '#d9a441')],
 'h6': [Z('w_brick'), D('#1', 'BUSIEST EXECUTION CHAMBER IN THE U.S.', '#b3302a'), C(DC, 1021, z0=1.0, z1=1.15)],
 'l1': [S3('ramp', phase='plan', cap='LET THE CAR GO?', v=4), Q(['OR WAS THE RAMP', 'THE *ONLY CHOICE?'])],
 'l2': [X('title', title='WHAT WOULD YOU HAVE DONE?', sub='TELL US IN THE COMMENTS', size=100), X('title', title='THE TUNNEL', sub='WATCH NEXT: EL CHAPO\'S ESCAPE', size=140)],
}
MUSIC = [('o1', 'Interloper', 0.22), ('ch1', 'Investigations', 0.20), ('ch2', 'Long Note Four', 0.20), ('ch3', 'Crypto', 0.18), ('ch4', 'Darkling', 0.20), ('ch5', 'Night Vigil', 0.20), ('ch6', 'Lightless Dawn', 0.20), ('ch7', 'Hitman', 0.18), ('ch8', 'Echoes of Time v2', 0.20)]
