PRON = [('Elam Lynds', 'Ee-lam Linds'), ('Lynds', 'Linds'), ('sinck sinck', 'sink sink'), ('Tocqueville', 'Toke-vil'), ('Luckey', 'Lucky'), ('Farnham', 'Far-num'), ('Ossining', 'Oss-ih-ning'), ('Rosenthal', 'Rose-en-thal'), ('Luciano', 'Loo-chee-ah-no'), ('Genovese', 'Jen-o-vay-zee'), ('Hartye', 'Har-tee'), ('Riordan', 'Reer-dan'), ('McGale', 'Mc-Gale'), ('Colman Domingo', 'Coal-man Do-ming-go')]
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
def G(view, cities, main, hl='United States of America', zoom=(1.0, 1.08), w=1): return (w, 'geo', dict(view=view, zoom=zoom, cities=[(c, l, 22, 12) for c, l in cities], main=main, hl=hl))
def Z(img, a=1.0, b=1.12, **k): return PL(img, z0=a, z1=b, **k)
CZ, DH, AR, DC, SJ = 'src_loc-film-00694362-execution-of-czolgosz-with-panorama-of-auburn-prison', 'src_down-the-hudson-1903', 'src_Arteries1941', 'src_202882_Design_for_Correction', 'src_gov.archives.arc.567645'
CT = {CZ: 'AUBURN PRISON · EDISON FILM, 1901', DH: 'THE HUDSON RIVER · 1903 FILM', AR: 'NEW YORK · 1941 FILM', DC: 'FILE FOOTAGE · U.S. PRISON, 1960s', SJ: 'FILE FOOTAGE · U.S. PRISON, c. 1970'}
def C(clip, ss, w=1, tag=None, **k): return (w, 'clip', dict(clip=clip + '.mp4', ss=ss, tag=CT[clip] if tag is None else tag, z0=k.pop('z0', 1.0), z1=k.pop('z1', 1.08), **k))
VIEWS = {'ny': (-80.5, -69.5, 39.0, 45.5)}
CITIES = {'nyc': (-74.0, 40.71), 'oss': (-73.86, 41.15), 'auburn': (-76.56, 42.93), 'albany': (-73.76, 42.65)}
ROLL = ['dark']
CAP = (4.5, 5.5)
EXTRA = dict(o2=0.8, o3=1.0, o4=1.2, a0=0.8, a5=1.0, b5=1.2, c4=1.0, d6=1.2, e7=1.0, f4=1.2, g5=1.2, l1=1.0, l2=3.5)
FP = 'FILE PHOTO'
OLD = '19TH-CENTURY PRISON PHOTO'
AUTOTAG = dict(cell1910='A SING SING CELL · c. 1910 (LOC)', oldblock1938='THE OLD CELL BLOCK · 1938 (LOC)', chair1915='SING SING DEATH CHAMBER · 1915 (LOC)', osb1='WARDEN THOMAS MOTT OSBORNE (LOC)', sanat='"THE SING SING SANATORIUM" · 1906 CARTOON (LOC)', ss1910a='SING SING · c. 1910 (LOC)', ss1910b='SING SING · c. 1910 (LOC)', plan1820='PLAN OF THE PRISON AT MOUNT PLEASANT · 1820s (LOC)', osb1916='SING SING · 1916 (LOC)', gunmen='GUNMEN GOING TO SING SING · 1912 (LOC)', osb1916b='SING SING · 1916 (LOC)', clancy='WARDEN J.M. CLANCY · 1913 (LOC)', whitey='GUNMEN ARRIVING AT SING SING · 1912 (LOC)', becker1='TAKING BECKER TO SING SING · 1912 (LOC)', becker2='TAKING BECKER TO SING SING · 1912 (LOC)', becker3='BECKER ON THE WAY TO SING SING (LOC)', becker4='LT. CHARLES BECKER AT SING SING (LOC)', knit='PRISONERS AT SING SING · 1915 (LOC)', offices='OFFICES AND PRISON, OSSINING · c. 1910 (LOC)', lawes='LEWIS E. LAWES (LOC)', hudson2='THE HUDSON RIVER (POSTCARD)', hudson3='THE HUDSON RIVER (STEREOVIEW)', atlanta='PRISON CELL BLOCK · c. 1910 (LOC, NOT SING SING)', beckerp='CHARLES BECKER, 1870–1915 (LOC)',
 pc_post='SING SING PRISON (POSTCARD)', pc_stereo='FEMALE CONVICTS, SING SING (NYPL)', fl_aer='SING SING FROM THE AIR (LOC)', pc_aer='AERIAL VIEW OF SING SING (POSTCARD)', oss_station='OSSINING STATION', oss_clock='OSSINING, NEW YORK', oss_house='OSSINING, NEW YORK', oss_church='OSSINING, NEW YORK', tz1='THE HUDSON RIVER', tz2='THE HUDSON RIVER', oss_fire='OSSINING AT NIGHT', oss_bld='OSSINING, NEW YORK', oss_st='DOWNTOWN OSSINING',
 cb1=FP, cb2=FP, cb3=FP, aub_gate='AUBURN PRISON', aub_cells=OLD, aub_old=OLD, aub_chapel=OLD, aub_dynamo=OLD, aub_walls=OLD, celldoor=FP, es_corr=FP, quarry='MARBLE QUARRY (FILE PHOTO)', quarry_old='MARBLE QUARRY (FILE PHOTO)', gct='GRAND CENTRAL, NEW YORK (POSTCARD)', hud1='THE HUDSON RIVER', hud2='THE HUDSON RIVER')
SEGROLL = dict(o=[Z('hud1'), Z('oss_fire')], a=[C(DH, 32), Z('aub_old'), Z('hudson3')], b=[C(DC, 921), Z('es_corr'), Z('aub_cells', 1.1, 1.0)], c=[C(AR, 340), Z('gct'), C(AR, 186)], d=[Z('atlanta'), C(DC, 943), Z('cell1910', 1.12, 1.0), Z('cb1', 1.1, 1.0), C(SJ, 806, z0=1.1, z1=1.0), Z('es_corr', 1.1, 1.0)], e=[Z('oss_church'), C(AR, 182), Z('hudson3', 1.1, 1.0), Z('aub_old', 1.1, 1.0), Z('quarry', 1.1, 1.0)], f=[C(DC, 61), Z('hud2'), C(SJ, 790), Z('tz2', 1.1, 1.0), Z('quarry', 1.0, 1.1)], g=[Z('oss_bld'), Z('oss_house'), Z('cb2'), Z('quarry_old', 1.1, 1.0), Z('oss_church', 1.1, 1.0)], l=[Z('oss_fire', 1.1, 1.0), C(DH, 6)])
PLAN = {
 'o1': [C(DH, 3), Z('fl_aer'), G('ny', [('nyc', 'NEW YORK CITY'), ('oss', 'SING SING')], 'oss')],
 'o2': [C(AR, 254, tag='UP THE HUDSON · 1941 FILM'), Q(['"UP THE', '*RIVER"'])],
 'o3': [Z('quarry_old'), Z('chair1915'), Z('becker1'), Z('lawes', 1.1, 1.0), D('614', 'EXECUTIONS', '#b3302a')],
 'o4': [Z('pc_aer'), D('1826', 'TO TODAY', '#d9a441'), Z('cell1910')],
 'a0': [X('title', title='SUBSCRIBE', sub='NEXT: MEXICO\'S "BLACK PALACE"', size=150), Z('pc_post')],
 'ch1': [X('chapter', num=1, title='Stone Upon Stone', bgimg=I('quarry'))],
 'a1': [Z('aub_gate'), C(CZ, 14, tag='AUBURN PRISON · EDISON FILM, 1901'), Q(['ELAM LYNDS:', 'BREAK THEM *FIRST'])],
 'a2': [G('ny', [('oss', 'SING SING'), ('nyc', 'NEW YORK'), ('auburn', 'AUBURN')], 'oss'), C(DH, 12), Q(['"SINCK SINCK"', '*STONE UPON STONE'])],
 'a3': [D('100', 'CONVICTS · MAY 1825', '#cfcfcf'), C(DH, 112), Q(['NO CELLS. NO WALL.', 'THEY BUILT *THEIR OWN PRISON'])],
 'a4': [Z('quarry'), Z('plan1820', 1.0, 1.15, f0=(0.5, 0.5), f1=(0.3, 0.5)), D('~7 × 3.5 FT', 'ONE CELL', '#b3302a'), Z('cell1910', 1.1, 1.0)],
 'a5': [Z('aub_walls'), L('THE MODEL PRISON', ['MARBLE SOLD', 'GRACE CHURCH, MANHATTAN', 'IT PAID FOR ITSELF'])],
 'ch2': [X('chapter', num=2, title='The Silence', bgimg=I('aub_cells'))],
 'b1': [L('THE AUBURN SYSTEM', ['WORK TOGETHER BY DAY', 'SLEEP ALONE AT NIGHT', 'NOT A WORD', 'NOT A LOOK']), Z('aub_dynamo')],
 'b2': [C(SJ, 440), Q(['LOCKSTEP.', 'EYES *DOWN']), C(DC, 37)],
 'b3': [D('1831', 'ALEXIS DE TOCQUEVILLE VISITS', '#d9a441'), Z('ss1910b'), Q(['HUNDREDS OF MEN', 'IN *TOTAL SILENCE'])],
 'b3b': [D2('~900', 'CONVICTS', '~30', 'GUARDS'), C(SJ, 427)],
 'b4': [Z('aub_chapel', 1.1, 1.0), L('REFORMERS', ['CHAPLAIN JOHN LUCKEY', 'ELIZA FARNHAM · WOMEN\'S WARD', 'DICKENS IN THE LIBRARY']), Z('pc_stereo'), C(DC, 1021)],
 'b5': [D2('PUNISHMENT', '', 'REFORM', '', vs=True), Z('offices')],
 'ch3': [X('chapter', num=3, title='Up the River', bgimg=I('hudson2'))],
 'c1': [C(DH, 100), C(AR, 244, tag='COMMUTER TRAIN · 1941 FILM'), Q(['"UP THE RIVER"', 'RECORDED FROM *1891']), Z('hudson2', 1.1, 1.0)],
 'c2': [C(AR, 50), D('1904', 'MONK EASTMAN · 10 YEARS', '#cfcfcf')],
 'c3': [Z('beckerp'), D('1912', 'NYPD LT. CHARLES BECKER', '#b3302a'), Z('becker2'), Z('becker4'), Z('gunmen'), D('JULY 1915', 'BECKER EXECUTED', '#b3302a')],
 'c4': [Z('whitey'), L('SENT UP THE RIVER', ['MOB BOSSES', 'MURDER INC. HITMEN', 'SWINDLERS · BANK ROBBERS']), D('1936', 'LUCKY LUCIANO · 62 COUNTS', '#d9a441'), C(AR, 314)],
 'c5': [C(AR, 248, tag='NEW YORK · 1941 FILM'), Z('offices', 1.1, 1.0)],
 'ch4': [X('chapter', num=4, title='Old Sparky', bgimg=I('chair1915'))],
 'd1': [D('1890', 'NEW YORK: THE FIRST ELECTRIC CHAIR', '#b3302a'), C(CZ, 122, tag='RE-ENACTMENT · EDISON FILM, 1901')],
 'd2': [Z('ss1910a'), D('JULY 7, 1891', '4 MEN · ONE DAY', '#b3302a')],
 'd3': [Z('chair1915', 1.0, 1.15), Q(['THE CORRIDOR TO THE CHAIR:', '*"THE LAST MILE"']), C(DC, 960)],
 'd4': [D('1928', 'RUTH SNYDER', '#cfcfcf'), Q(['A CAMERA', 'STRAPPED TO HIS *ANKLE']), Z('cb3')],
 'd4b': [Z('celldoor', 1.1, 1.0), L('THE CHAIR', ['1936 · ALBERT FISH', '1940s · MURDER INC.', 'AND HUNDREDS OF OTHERS'])],
 'd5': [D('JUNE 19, 1953', 'JULIUS AND ETHEL ROSENBERG', '#b3302a'), C(CZ, 142, tag='RE-ENACTMENT · EDISON FILM, 1901'), Q(['STILL ONE OF THE MOST', '*DEBATED EXECUTIONS'])],
 'd6': [D('614', 'PUT TO DEATH AT SING SING', '#b3302a'), D('AUG 15, 1963', 'THE LAST · EDDIE LEE MAYS', '#cfcfcf'), Z('oldblock1938')],
 'ch5': [X('chapter', num=5, title='The Warden Who Hated the Chair', bgimg=I('lawes'))],
 'e1': [Z('osb1'), D('1914', 'THOMAS MOTT OSBORNE', '#d9a441'), Z('osb1916'), Q(['A WEEK INSIDE AUBURN', '*IN DISGUISE'])],
 'e2': [Z('lawes'), D('1920–1941', 'WARDEN LEWIS LAWES', '#d9a441')],
 'e3': [Z('knit'), L('UNDER LAWES', ['SPORTS TEAMS', 'EDUCATION', 'MUSIC AND THEATER', 'THE YANKEES CAME TO PLAY']), Q(['THE *BLACK SHEEP', 'ALL GAMES AT HOME']), Z('osb1916b', 1.1, 1.0)],
 'e4': [D('1935', 'STARTING QB + 2 STARTERS ESCAPE', '#b3302a'), Z('ss1910b', 1.1, 1.0)],
 'e5': [D('303', 'EXECUTIONS HE OVERSAW', '#b3302a'), Z('chair1915', 1.12, 1.0)],
 'e6': [Q(['"UNTIL I HAVE THE INFALLIBILITY', 'OF HUMAN *JUDGMENT DEMONSTRATED TO ME"', '— LEWIS LAWES, 1923']), Z('osb1', 1.1, 1.0), Q(['"NOBODY KILLED MORE PEOPLE,', 'WITH MORE *REGRET"', '— THE NEW YORK TIMES'])],
 'e7': [D('1932', '"20,000 YEARS IN SING SING"', '#d9a441'), C(AR, 336), Z('clancy')],
 'ch6': [X('chapter', num=6, title='Over the Wall', bgimg=I('ss1910a'))],
 'f1': [Z('fl_aer', 1.1, 1.0), C(AR, 256, tag='THE HUDSON LINE · 1941 FILM')],
 'f2': [D('DEC 1932', 'WILLIE SUTTON · OVER THE WALL', '#d9a441'), Z('aub_walls', 1.1, 1.0)],
 'f3': [D('APRIL 1941', 'THE BLOODIEST ESCAPE', '#b3302a'), C(SJ, 806), L('KILLED', ['CORRECTION OFFICER JOHN HARTYE', 'OFFICER JAMES FAGAN', 'ESCAPEE JOHN WATERS']), Z('cb1')],
 'f4': [C(DH, 40), Q(['ACROSS THE HUDSON.', 'THEN *BLOODHOUNDS']), D('JUNE 1942', 'RIORDAN AND McGALE EXECUTED', '#b3302a')],
 'ch7': [X('chapter', num=7, title='Sing Sing Today', bgimg=I('oss_st'))],
 'g1': [Z('oldblock1938', 1.1, 1.0), D('1943', 'BARS DONATED TO THE WAR EFFORT', '#cfcfcf')],
 'g1b': [C(AR, 392, tag='THE HUDSON · 1941 FILM'), Z('pc_post', 1.1, 1.0)],
 'g2': [D2('1970', 'OSSINING CORRECTIONAL', '1985', 'SING SING AGAIN'), Z('oss_clock')],
 'g3': [Z('oss_station'), D('~1,500', 'MEN INSIDE TODAY', '#cfcfcf'), Z('tz1')],
 'g4': [L('TODAY', ['COLLEGE CLASSES', 'REHABILITATION THROUGH THE ARTS']), D('2023', '"SING SING" · OSCAR-NOMINATED FILM', '#d9a441'), Z('oss_st', 1.1, 1.0)],
 'g5': [Z('pc_aer', 1.1, 1.0), Q(['THE FIRST CELL BLOCK', 'STILL *STANDS'])],
 'l1': [D2('PUNISH?', '', 'CHANGE?', '', vs=True), Z('hud1')],
 'l2': [X('title', title='THE BLACK PALACE', sub='NEXT: LECUMBERRI, MEXICO CITY', size=140), Z('tz2'), X('title', title='WHAT DO YOU THINK?', sub='TELL US IN THE COMMENTS', size=110)],
}
MUSIC = [('o1', 'Interloper', 0.22), ('ch1', 'Long Note Four', 0.20), ('ch2', 'Lightless Dawn', 0.20), ('ch3', 'Investigations', 0.20), ('ch4', 'Darkling', 0.20), ('ch5', 'Night Vigil', 0.20), ('ch6', 'Hitman', 0.18), ('ch7', 'Echoes of Time v2', 0.20)]
