VOICE_CFG = 'ray'
PRON = [('SHU', 'shoe'), ('Woodfox', 'Wood-fox'), ('burpees', 'bur-peez'), ('Ashker', 'Ash-ker'), ('Kalief', 'Ka-leef')]
import os as _os
_IMG = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'img')
def I(n): return n if _os.path.exists(_os.path.join(_IMG, n + '.jpg')) else 'dark'
def Z(img, a=1.0, b=1.12, **k): return (1, 'plain', dict(img=I(img), z0=a, z1=b, **k))
def ZO(img, a=1.12, b=1.0, **k): return Z(img, a, b, **k)
def X(kind, w=1, **k): return (w, kind, k)
def TT(title, sub, size=200, bg=None, w=1): return X('title', w=w, title=title, sub=sub, size=size, **({'bgimg': I(bg)} if bg else {}))
def Q(lines, bg='dark', w=1, **k): return (w, 'quote', dict(lines=lines, bgimg=I(bg) if bg != 'dark' else 'dark', **k))
def C(clip, ss, w=1, tag='', **k): return (w, 'clip', dict(clip=clip + '.mp4', ss=ss, tag=tag, z0=k.pop('z0', 1.0), z1=k.pop('z1', 1.08), **k))
def RAYC(n, w=4): return [C(n, 0, w=w, sat=1.0, z0=1.0, z1=1.05)]
def S3(kind, w=2, **k): return (w, kind, k)
def CH(n, title, bg): return [X('chapter', num=n, ksize=48, title=title, bgimg=I(bg))]
def DOC(head, lines, w=2): return X('doc', w=w, head=head, lines=lines)
def LST(head, items, img='dark', w=2): return X('list', w=w, head=head, items=items, img=I(img))
def TL(events, w=3, **k): return (w, 'timeline', dict(events=events, **k))
def BARS(bars, w=3, **k): return (w, 'bars', dict(bars=bars, **k))
def TAG(w=3, **k): return (w, 'tag', k)
_CL = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'clips')
def HAS(n): return _os.path.exists(_os.path.join(_CL, n + '.mp4'))
def ALT(key, vis): return RAYC(key, 3) if HAS(key) else vis
def SQ(w=3, **k): return (w, 'squad', k)
VIEWS = {}
CITIES = {}
LEAD = 0.0
CAP = (4.5, 5.0)
RAYS = ['R%02d' % i for i in range(1, 10)]
EXTRA = {k: -1.25 for k in RAYS if HAS(k)}
ROLL = ['dark']
IL = ' · ILLUSTRATIVE'
SEGROLL = dict(n=[Z('dark')])
import wave as _wave
import importlib.util as _iu
_sp = _iu.spec_from_file_location('_scr', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'script.py')); _sm = _iu.module_from_spec(_sp); _sp.loader.exec_module(_sm); _S = _sm.S
_DUR = {}
for _i, (_k, _kind, _t) in enumerate(_S):
    try:
        _w = _wave.open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'vo', '%03d.wav' % _i)); _DUR[_k] = _w.getnframes() / _w.getframerate()
    except Exception: _DUR[_k] = 4.0
_P = {
 'intro': 'esp_corr tiers_long bw_door_light wire_bw tower_bw esp_bw cb_bw hall_dark s_door_bw s_dark_bars s_door_g s_cell_bed s_white_cell fluor ceil_dark s_frost dkcell esp_bw alc_night s_corr_doors door11 sol_cells s_mesh_dark tiers_bw n_tower chair_cell',
 'hole': 'esp_c1 esp_c2 esp_long esp_cells hall_doors hall_y hall_yd cells_steel old_tier cb_rail bridge_corr gate_dark esp_hub old_cells long_hall hall_doors s_corr_doors s_color_doors s_wood_corr s_wood2 s_arch_corr corr_doors corr_cells esp_bw hall_cage hall_e hall_empty door10 door11 door_bars s_door_g s_door2 s_open s_door3 cuffs cuffs2 cuffs_dark shack_wall jumpsuit stereo_cb wire_bw j_orange sol_seo grey_walls tiers2 tiers_bw cb_long',
 'cell': 'sol_greenwall dkcell chair_cell cells_open esp_stone stereo_cb tiers_win bars_rust s_cell_bed s_white_cell s_cell_win s_cell_win2 bw_door_light s_frost s_frost_blue s_glass s_win_bars s_stone_door s_door_bw s_door_bw2 dkcell toilet_old toilet_x cells_steel cell_empty stone_cell c_stone bw_cell bwcell2 dkcell chair_cell fluor ceil_light ceil_dark diffuser slit sol_alc empty_room door_rust st_door',
 'slot': 'lockers hall_wet hall_shine cells_steel esp_c3 door_blur tiers_c tiers_red s_door_g s_slots s_slots s_door_g s_door3 lockers din_hall2 cuffs cuffs_old2 cuffs_rack shower shower_rm hall_wet s_bars_blue green_bars s_dark_bars door10 st_door sol_seo hall_dark s_corr_doors corr_decay',
 'cage': 'wire1 wire2 wire_fence wire_sky wire_trees wire_gold wire_wall red_fence tower1 tower3 s_cage_walk s_chain s_chain_blur s_mesh_dark s_pullup chainwire wire_sky rz0 rz1 rz2 rz3 rz9 w_yard yard_c yard_brick yard_blue yard_castle s_out_row s_skylight fence9 tw_lattice pushup tunnel books pen notebook letter dfence dbl_fence',
 'sil': 'tunnel tun_dark tun_light door_blur esp_bw2 bw_door_light sol_greenwall hall_dark esp_hub empty_room tunnel tun_dark alc_night hall_shine dkcell chair_cell bw_door_light fluor ceil_dark s_mesh_dark s_frost corr_decay door_rust s_door_bw bwcell2 bw_cell stone_cell esp_stone wire_dusk sol_cells sol_alc hall_dark dark_hall s_door_g',
 'years': 'tower2 tower4 tower5 tower6 wire_dusk pr_night alc_night esp_stone old_tier stereo_cb pb_aer cc_coast cc_forest cc_light tower5 grey_walls old_tier mus_bldg gate_dark sol_cells s_white_cell s_cell_win letter books pen s_door_bw2 s_arch_corr walls_bw hall_cage tiers_bw',
 'un': 'esp_bw2 hall_shine un_flags2 un_hall un_flags2 s_white_cell s_cell_win2 s_frost_blue dkcell sol_alc s_glass corr_decay',
 'ny': 'hall_e hall_doors tiers_win hall_y alb_bw alb_cap alb_senate s_open hall_e hall_doors tiers2 door10 s_color_doors fence_lights',
 'states': 'tower1 tower3 wire_bw wire_wall cb_rail esp_c2 tiers_long long_hall bridge_corr gatehouse grey_walls s_corr_doors esp_bw hall_cage tiers_bw gavel_b ct_a wire_bw rz2 dfence wire_sky',
 'out': 'pr_night red_fence wire_dusk tower6 hall_shine gate_dark tun_light bus_st2 bus_st2 bus_night bus_st3 bus_st4 bus_trails crowd_night crowd_night s_open s_door2 hall_shine win_yard win_row fence_lights gatehouse pr_night empty_room s_skylight gavel_b ct_a',
}
POOLS = {k: [n for n in v.split() if _os.path.exists(_os.path.join(_IMG, n + '.jpg'))] for k, v in _P.items()}
CHAP = {'n0': 'intro', 'n1': 'intro', 'n9': 'intro', 'n10': 'intro'}
for _p, _ks in [('hole', 'n2 n2b n2c n2d'), ('cell', 'n3 n3b n3c n3d n3e'), ('slot', 'n4 n4b n4c n4d n4e'), ('cage', 'n5 n5b n5c n5d'),
                ('sil', 'n6 n6b n6c n6d n6e'), ('years', 'n7 n7b n7c n7d'), ('un', 'n7e'), ('ny', 'n8'), ('states', 'n8b'), ('out', 'n8c n8d n8e')]:
    for _k in _ks.split(): CHAP[_k] = _p
TAGS = {n: IL[3:] for n in ['s_door_bw', 's_door_g', 'hall_doors', 's_cell_bed', 's_white_cell', 's_cell_win', 's_cell_win2', 'bw_door_light', 's_cage_walk', 's_out_row', 's_corr_doors',
        's_color_doors', 's_wood_corr', 's_wood2', 's_arch_corr', 'dkcell', 'toilet_old', 'cells_steel', 'shower_rm', 'hall_wet', 'jumpsuit', 'stereo_cb', 'crowd_night', 'crowd_night', 'bus_st2', 'bus_night']}
TAGS.update({'pb_aer': 'PELICAN BAY STATE PRISON · AERIAL', 'cc_light': 'CRESCENT CITY, CALIFORNIA', 'cc_coast': 'CALIFORNIA NORTH COAST', 'un_flags2': 'UNITED NATIONS · GENEVA', 'un_flags2': 'UNITED NATIONS · GENEVA',
             'un_hall': 'UNITED NATIONS · GENEVA', 'alb_bw': 'NEW YORK STATE CAPITOL · ALBANY', 'alb_cap': 'NEW YORK STATE CAPITOL · ALBANY', 'alb_senate': 'NEW YORK STATE SENATE', 'wire_dusk': 'RIKERS ISLAND · AERIAL',
             'esp_stone': 'RIKERS ISLAND', 'wire_bw': 'CONFISCATED WEAPONS · IDAHO STATE CORRECTIONAL INSTITUTION', 'old_tier': 'A FORMER PRISON · NOW A MUSEUM', 'tower5': 'ILLUSTRATIVE'})
CARDS = {
 'n0': [(3, TT('6 × 9 FT', 'ROUGHLY · A TYPICAL SOLITARY CELL', 240, 's_cell_bed')), (7, Q(['TOMORROW, THE SAME.', '*NOBODY TELLS YOU HOW LONG.'], 'tun_dark'))],
 'n1': [(1, TT('122,000+', 'IN SOLITARY ON ANY GIVEN DAY · SOLITARY WATCH / UNLOCK THE BOX · 2023', 220, 'esp_bw')),
        (4, LST('ITS NAMES', ['RESTRICTIVE HOUSING', 'SEGREGATION', 'THE SHU', '*THE HOLE'], 'alc_night')),
        (99, X('title', title='SUBSCRIBE', sub='THERE’S A LOT MORE COMING', size=170, bgimg=I('tower2')))],
 'n2': [(3, TT('DISCIPLINARY', 'PUNISHMENT · A SET NUMBER OF DAYS', 200, 'hall_doors'))],
 'n2b': [(2, LST('SENT TO THE HOLE FOR', ['A CELL PHONE', 'DRUGS', 'TALKING BACK', '*REFUSING A CELL'], 's_color_doors'))],
 'n2c': [(1, LST('THREE KINDS', ['DISCIPLINARY · PUNISHMENT', 'ADMINISTRATIVE · “A THREAT”', '*PROTECTIVE CUSTODY · FOR YOUR SAFETY'], 's_wood_corr'))],
 'n2d': [(4, Q(['AT THE END OF THE HALL,', '*ONE DOOR IS OPEN.'], 's_corr_doors'))],
 'n3': [(2, TT('6×9 · 7×12', 'FEET · TYPICAL SOLITARY CELLS', 220, 's_white_cell'))],
 'n3b': [(2, LST('THE CELL', ['A STEEL OR CONCRETE BED', 'A STEEL TOILET-SINK', 'A CONCRETE DESK · A STOOL', '*A NARROW WINDOW · OR NONE'], 's_cell_win'))],
 'n3c': [(3, Q(['NAMES. DATES.', '*TALLY MARKS.'], 's_door_bw2'))],
 'n3d': [(2, Q(['THE LIGHT', '*NEVER FULLY GOES OFF.'], 'fluor'))],
 'n3e': [(3, LST('AT FIRST', ['A JUMPSUIT', 'A BLANKET · A TOWEL', 'A TOOTHBRUSH', '*A SMALL BAR OF SOAP'], 'bw_door_light')), (7, LST('EARNED BACK', ['BOOKS', 'A SHORT, FLEXIBLE PEN', 'A RADIO', '*SOMETIMES A TABLET'], 'books'))],
 'n4': [(3, TT('THE SLOT', 'FOOD PORT · TRAY SLOT', 250, 's_door_g'))],
 'n4b': [(3, Q(['EVERY MEAL.', 'ALONE.', '*FACING THE SAME WALL.'], 'lockers'))],
 'n4c': [(2, LST('THROUGH THE SLOT', ['FOOD', 'MEDICATION', 'MAIL · ALREADY READ', '*YOUR WRISTS · FOR THE CUFFS'], 's_slots'))],
 'n4d': [(5, Q(['SOMETIMES THE SLOT', '*IS THE ONLY CONVERSATION.'], 's_slots'))],
 'n4e': [(2, TT('3 × A WEEK', 'SHOWERS · IN MANY UNITS', 230, 'hall_wet'))],
 'n5b': [(2, TT('A DOG RUN', 'WHAT MANY REC CAGES ARE COMPARED TO', 210, 's_cage_walk')), (6, Q(['THE ONLY THING YOU SEE', '*IS A SQUARE OF SKY.'], 's_skylight'))],
 'n5c': [(1, TT('1 HOUR', 'OUTSIDE · OFTEN 5 DAYS A WEEK', 250, 's_chain'))],
 'n5d': [(2, LST('THE OTHER 23 HOURS', ['PUSH-UPS · BURPEES', 'READING · WRITING', 'PACING · 3 STEPS EACH WAY', '*STUDYING LAW'], 'pushup'))],
 'n6b': [(3, Q(['THE SILENCE,', 'OR THE SCREAMING.', '*WHICH IS WORSE?'], 'tun_dark'))],
 'n6c': [(1, LST('WHAT PSYCHIATRISTS DESCRIBE', ['ANXIETY · PANIC', 'MEMORY PROBLEMS', 'PARANOIA', '*HALLUCINATIONS'], 'tunnel'))],
 'n6d': [(3, Q(['NOT ONLY THE ONES', '*WHO WERE ALREADY ILL.'], 'chair_cell'))],
 'n6e': [(4, TT('KALIEF BROWDER', '~2 YEARS IN SOLITARY AT RIKERS · NEVER CONVICTED', 190, 'wire_dusk'))],
 'n7': [(3, TT('NO END DATE', 'ADMINISTRATIVE SEGREGATION · MANY STATES', 200, 's_arch_corr'))],
 'n7b': [(2, TT('500+', 'MEN IN PELICAN BAY’S SHU FOR 10+ YEARS · PER PLAINTIFFS’ LAWYERS', 240, 'pb_aer')), (5, TT('78', 'FOR MORE THAN 20 YEARS', 300, 's_door_bw'))],
 'n7c': [(1, TT('~30,000', 'PRISONERS ON HUNGER STRIKE · CALIFORNIA · 2013', 220, 'cc_coast')), (3, TT('60 DAYS', 'HOW LONG IT LASTED', 260, 'cc_forest')),
         (6, DOC('ASHKER v. GOVERNOR OF CALIFORNIA · 2015', ['SETTLEMENT · FEDERAL CLASS ACTION', 'ENDS INDEFINITE SOLITARY FOR SUSPECTED GANG TIES', '*NO ONE IN PELICAN BAY SHU 5+ YEARS AGAINST THEIR WILL']))],
 'n7d': [(1, TT('~43 YEARS', 'ALBERT WOODFOX · IN SOLITARY IN LOUISIANA', 230, 'gate_dark')), (5, TT('FEB 19, 2016', 'RELEASED · HIS 69TH BIRTHDAY', 210, 'hall_shine'))],
 'n7e': [(1, DOC('THE NELSON MANDELA RULES · UNITED NATIONS · 2015', ['SOLITARY · 22+ HOURS A DAY WITHOUT MEANINGFUL CONTACT', '*MORE THAN 15 DAYS IN A ROW = PROLONGED', 'PROLONGED SOLITARY SHOULD BE PROHIBITED']))],
 'n8': [(1, DOC('NEW YORK · HALT SOLITARY CONFINEMENT ACT', ['PASSED 2021 · IN EFFECT 2022', 'GENERALLY 15 DAYS IN A ROW AT MOST', '*BANNED FOR SOME · UNDER 21 · OVER 55 · PREGNANT'])),
        (6, TT('90 DAYS', 'PARTS OF HALT SUSPENDED · DURING THE 2025 STRIKE', 230, 'alb_bw'))],
 'n8b': [(4, Q(['HOW LONG?', 'UNDER WHAT CONDITIONS?', '*WITH HOW MUCH HUMAN CONTACT?'], 'alb_senate'))],
 'n8c': [(4, Q(['ONE DAY, A CONCRETE ROOM.', '*THE NEXT, A BUS STATION.'], 'bus_trails'))],
 'n8d': [(1, DOC('JAMA NETWORK OPEN · 2019 · NORTH CAROLINA', ['PEOPLE RELEASED AFTER RESTRICTIVE HOUSING', '*24% MORE LIKELY TO DIE IN THE FIRST YEAR', 'FAR HIGHER RISK OF OPIOID OVERDOSE · FIRST 2 WEEKS'])),
         (5, TT('+24%', 'RISK OF DEATH · FIRST YEAR AFTER RELEASE', 260, 'crowd_night'))],
 'n8e': [(3, Q(['IT DOESN’T STAY IN THE ROOM.', '*IT WALKS OUT WITH HIM.'], 's_open'))],
 'n9': [(2, LST('24 HOURS IN THE HOLE', ['A STEEL DOOR', 'A TRAY THROUGH A SLOT', 'ONE HOUR IN A CAGE', 'THE SILENCE', '*FOR SOME, YEARS'], 'alc_night'))],
 'n10': [(1, X('title', title='TELL ME IN THE COMMENTS', sub='HOW LONG COULD YOU LAST?', size=120, w=2, bgimg=I('tower2')))],
}
CH_BG = {'c1': ('THE HOLE', 'hall_doors'), 'c2': ('THE CELL', 's_white_cell'), 'c3': ('THE SLOT', 's_door_g'), 'c4': ('THE CAGE', 's_cage_walk'),
         'c5': ('THE SILENCE', 'tun_dark'), 'c6': ('THE YEARS', 'pb_aer'), 'c7': ('GETTING OUT', 's_open')}
ALTS = {}
PLAN = {}
_last = {}
_t = 0.0
for _k, _kind, _txt in _S:
    _d = _DUR.get(_k, 4.0)
    if _kind == 'chapter':
        _n = int(_k[1:]); _title, _bg = CH_BG[_k]; PLAN[_k] = CH(_n, _title, _bg); _last[_bg] = _t; _t += _d + 1.5; continue
    if _k.startswith('R'):
        PLAN[_k] = ALT(_k, ALTS.get(_k, [Z('dark')])) if _k in ALTS else RAYC(_k, 3); _t += _d; continue
    _cards = CARDS.get(_k, [])
    _units = max(2, round(_d / 4.3))
    _cw = sum(c[1][0] for c in _cards)
    _np = max(1, _units - _cw)
    _pool = POOLS[CHAP[_k]]
    _seq = []
    _per = _d / max(1, _np + _cw)
    _tt = _t; _zi = 0
    _pos = {min(p, _np + len(_cards)): c for p, c in _cards}
    _slots = _np + len(_cards)
    _ci = sorted(_cards, key=lambda c: c[0]); _cards_left = list(_ci)
    for _j in range(_slots):
        if _cards_left and (_j >= _cards_left[0][0] or _slots - _j <= len(_cards_left)):
            _c = _cards_left.pop(0)[1]; _seq.append(_c); _tt += _per * _c[0]
            _bgn = _c[2].get('bgimg') or _c[2].get('img')
            continue
        _cands = sorted(_pool, key=lambda n: _last.get(n, -1e9))
        _name = next((n for n in _cands if _tt - _last.get(n, -1e9) > 65), _cands[0])
        _last[_name] = _tt
        _f = Z if _zi % 2 == 0 else ZO; _zi += 1
        _tag = TAGS.get(_name)
        _seq.append(_f(_name, tag=_tag) if _tag else _f(_name))
        _tt += _per
    PLAN[_k] = _seq
    _t += _d + 0.3
PIP = []
MUSIC = [('n0', 'Unseen Horrors', 0.12), ('c2', 'Night Vigil', 0.12), ('c3', 'Lightless Dawn', 0.12), ('c4', 'Gathering Darkness', 0.12), ('c5', 'Ossuary 6 - Air', 0.12), ('c6', 'Investigations', 0.12), ('c7', 'Dark Times', 0.12)]
PHOTO_SAT = 0.45
PLAN['n6'] = PLAN['n6'] + [ZO('s_door_bw2')]
PLAN['n10'] = PLAN['n10'] + [Z('alc_night')]
