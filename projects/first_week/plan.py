VOICE_CFG = 'ray'
PRON = []
PLAN = {}
import os as _os
_IMG = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'img')
def I(n): return n if _os.path.exists(_os.path.join(_IMG, n + '.jpg')) else 'dark'
def Z(img, a=1.0, b=1.12, **k): return (1, 'plain', dict(img=I(img), z0=a, z1=b, **k))
def X(kind, w=1, **k): return (w, kind, k)
def T(n, sub): return X('title', title='#' + str(n), sub=sub, size=230)
def Q(lines): return (1, 'quote', dict(lines=lines, bgimg='dark'))
def C(clip, ss, w=1, tag='', **k): return (w, 'clip', dict(clip=clip + '.mp4', ss=ss, tag=tag, z0=k.pop('z0', 1.0), z1=k.pop('z1', 1.08), **k))
def RAY(n): return C('ray%d' % n, 0, w=8, sat=1.0, z0=1.0, z1=1.05)
DC, SJ = 'src_202882_Design_for_Correction', 'src_gov.archives.arc.567645'
LEAD = 0.0
CAP = (4.5, 5.5)
ROLL = ['dark']
EXTRA = dict(n18=3.0)
AUTOTAG = {}
PLAN = {
 'r1': [RAY(1)],
 'n1': [Z('q00_03'), C(DC, 37), Z('q25_02'), Z('q02_00', 1.1, 1.0), Z('cb1')],
 'r2': [RAY(2)],
 'n2': [T(1, 'YOU STOP BEING A NAME'), Z('q17_00'), Z('celldoor'), C(DC, 61), Z('q28_02')],
 'n3': [T(2, 'YOU GET ALMOST NOTHING'), Z('q03_00'), Z('q04_03', 1.1, 1.0), Z('q24_00'), Z('pr6')],
 'r3': [RAY(3)],
 'n4': [Z('q06_03'), Z('cans'), Z('q06_10', 1.1, 1.0), Q(['STAMPS. COFFEE. NOODLES.', 'THE *CURRENCY'])],
 'n5': [T(4, 'NEVER ACCEPT A GIFT'), Z('q10_09'), Q(['A GIFT BECOMES A FAVOR.', 'A FAVOR BECOMES A *DEBT']), Z('m_dark'), Z('q15_08')],
 'n6': [T(5, 'COUNT TIME IS SACRED'), Z('q08_02'), C(SJ, 440), Z('cb2'), Z('q15_07'), Z('fz2')],
 'n7': [T(6, 'YOUR CELLMATE IS YOUR WORLD'), Z('pr2'), Z('q15_03'), Z('q24_02'), Q(['~6 × 9 FEET', 'FOR *TWO MEN'])],
 'n8': [Z('pr3'), Z('q10_04', 1.1, 1.0), Z('cell1910'), Z('pr7')],
 'n9': [T(7, "DON'T ASK WHAT HE'S IN FOR"), Z('fz3'), Z('q21_11'), Z('es_corr')],
 'n10': [T(8, 'BUT THEY MAY CHECK YOURS'), Z('q17_00', 1.12, 1.0), Z('q08_09'), Z('pr1'), Q(['PROTECTIVE', '*CUSTODY'])],
 'n11': [T(9, 'THE CHOW HALL HAS A MAP'), Z('q12_11'), Z('q12_09'), Z('q12_10'), Q(['WATCH FIRST.', '*EAT LATER'])],
 'n12': [T(10, 'THE TV IS NOT YOURS'), Z('q12_00'), Z('q29_06'), Z('q18_00')],
 'n13': [T(11, 'YOUR WORD IS ALL YOU HAVE'), Z('pr4'), Z('q15_09'), Z('q08_06')],
 'n14': [T(12, 'EVERY CALL IS RECORDED'), Z('q21_02'), C(DC, 943), Q(['SAY', '*LESS']), Z('q21_04')],
 'n15': [T(13, 'THE NOISE NEVER STOPS'), Z('q15_10'), Z('q08_07'), Z('m_hall'), Z('pr_tun'), Z('q15_01')],
 'n16': [T(14, 'TIME MOVES DIFFERENTLY'), Z('q18_01'), Z('lb_shelf2'), C(DC, 1021), Z('q10_03'), Z('pr5')],
 'n17': [T(15, 'MIND YOUR BUSINESS'), Z('q20_02'), Z('q19_00'), Z('fz5'), Z('q19_04'), Z('fz1')],
 'n18': [Z('q20_10'), Z('fz4'), X('title', title='THE FIRST YEAR', sub='SUBSCRIBE · COMING NEXT', size=140), X('title', title='WHICH ONE?', sub='TELL US IN THE COMMENTS', size=140)],
}
MUSIC = [('r1', 'Dark Times', 0.16), ('n5', 'Investigations', 0.16), ('n11', 'Lightless Dawn', 0.16), ('n16', 'Night Vigil', 0.16)]
PIP = [('n5', 'ray1.mp4', 0), ('n9', 'ray3.mp4', 0), ('n13', 'ray2.mp4', 0), ('n17', 'ray1.mp4', 4)]
