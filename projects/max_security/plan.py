VOICE_CFG = 'ray'
PRON = [('Angola', 'An-go-la')]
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
 'intro': 'cb_long2 esp_corr tiers_long cb_bw hall_dark alc_night tower_blue wire_bw esp_bw bw_door_light fence_yard cells_steel tiers_c bunk_bw tower_g',
 'count': 'tiers_long tiers_c old_tier esp_c1 esp_c2 cb_rail hall_doors hall_y hall_yd cells_steel esp_long cb_long2 bridge_corr tiers_red tiers_win s_corr_doors esp_hub lock_bars bars_rust2 alc_night tun_light hall_shine s_color_doors',
 'cell': 'bunk_bw bunk_cell bed_old cell_dark2 dkcell s_cell_bed s_cell_win s_cell_win2 chair_cell cells_open toilet_old toilet_x sol_greenwall bed_window mattress_hall lockers bars_rust esp_stone s_white_cell cuffs_new cuffs_steel cuffs_rust s_door_bw2',
 'chow': 'chow_tables kitchen_steel kitchen_bw noodles_tray ramen_top ramen_pile ramen_block maruchan noodles_close coffee_pour stamps_row stamps_bw hall_wet hall_e lockers esp_c3 hall_shine',
 'yard': 'yard_shadow yard_wall yard_wall2 yard_fence fence_yard fence_city fence_bw wire1 wire2 wire_fence wire_sky wire_trees wire_gold wire_wall tower1 tower2 tower3 tower4 tower5 tower6 tower_bw tower_blue tower_g red_fence s_cage_walk s_chain',
 'job': 'laundry_old laundry_bins laundry_room laundry_vint kitchen_steel kitchen_bw plate_ny plate_old plate_old2 plate_ab sew_factory sew_old sew_dark factory_blue red_phone phone_booths pay_phone pay_phone2',
 'angola': 'angola_gate angola_aer angola_ferry cotton1 cotton2 cotton3 cotton4 cotton_farm sunset_field',
 'lock': 'lock_bars bars_rust2 s_door_bw s_door2 s_door3 gate_dark port_gate gate_round sack sack2 sack_white hall_doors esp_c1 tun_dark cells_steel s_corr_doors esp_long old_tier',
 'texas': 'tx_holliday tx_walls thermo thermo2 thermo3 gauge_heat fan_ceiling fan_vent wire_dusk pr_night fence_city',
 'night': 'alc_night pr_night hall_dark tun_dark tunnel bw_door_light env_old letter_old letter_old2 calendar letter notebook books bed_window cell_dark2 tower_bw alc_tower wire_dusk door_blur esp_bw2 visit_old visit_win bars_visit',
}
POOLS = {k: [n for n in v.split() if _os.path.exists(_os.path.join(_IMG, n + '.jpg'))] for k, v in _P.items()}
CHAP = {'n0': 'intro', 'n1': 'intro', 'n9': 'intro', 'n10': 'intro'}
for _p, _ks in [('count', 'n2 n2b n2c'), ('cell', 'n3 n3b n3c n3d n3e n3f'), ('chow', 'n4 n4b n4c n4d n4e'), ('yard', 'n5 n5b n5c n5d'),
                ('job', 'n6 n6b n6c n6e'), ('angola', 'n6d'), ('lock', 'n7 n7b n7e n7f'), ('texas', 'n7c n7d'), ('night', 'n8 n8b n8c n8d')]:
    for _k in _ks.split(): CHAP[_k] = _p
TAGS = {n: IL[3:] for n in ['bunk_bw', 'bunk_cell', 'bed_old', 'cell_dark2', 'dkcell', 's_cell_bed', 's_cell_win', 's_cell_win2', 'cells_open', 'toilet_old', 'toilet_x', 'bed_window', 'mattress_hall',
        'yard_shadow', 'yard_wall', 'yard_wall2', 'yard_fence', 'laundry_old', 'laundry_bins', 'laundry_room', 'laundry_vint', 'kitchen_steel', 'kitchen_bw', 'sew_factory', 'sew_old', 'sew_dark', 'factory_blue',
        'cotton1', 'cotton2', 'cotton3', 'cotton4', 'cotton_farm', 'sunset_field', 'hall_doors', 's_corr_doors', 's_color_doors', 'cells_steel', 'hall_wet', 'visit_old', 'visit_win', 'bars_visit', 's_door_bw', 'esp_stone', 'wire_bw', 'wire_dusk']}
TAGS.update({'angola_gate': 'LOUISIANA STATE PENITENTIARY · ANGOLA', 'angola_aer': 'LOUISIANA STATE PENITENTIARY · AERIAL', 'angola_ferry': 'ANGOLA, LOUISIANA',
             'tx_holliday': 'HOLLIDAY UNIT · HUNTSVILLE, TEXAS', 'tx_walls': 'HUNTSVILLE, TEXAS', 'chow_tables': 'OHIO PENITENTIARY · HISTORIC', 'alc_tower': 'ALCATRAZ · A FORMER PRISON',
             'old_tier': 'A FORMER PRISON · NOW A MUSEUM'})
_SUBS = (99, X('title', title='SUBSCRIBE', sub='THERE’S A LOT MORE COMING', size=170, bgimg=I('tower2')))
CARDS = {
 'n0': [(3, TT('5:30 AM', 'COUNT TIME · A TYPICAL MORNING', 240, 'cb_long2')), (7, Q(['NOBODY MOVES', '*UNTIL THE NUMBERS CLEAR.'], 'tiers_long'))],
 'n1': [(1, TT('~1.2 MILLION', 'PEOPLE IN STATE & FEDERAL PRISONS · BJS', 200, 'esp_bw')), (3, TT('376', 'MAXIMUM SECURITY FACILITIES · BJS CENSUS · 2019', 300, 'tower_blue')),
        (6, LST('TODAY', ['THE COUNT · THE CELL', 'CHOW · THE YARD', 'THE JOB · LOCKDOWN', '*LIGHTS OUT'], 'alc_night')), _SUBS],
 'n2': [(3, LST('A STANDING COUNT', ['ON YOUR FEET', 'FACE VISIBLE', 'SOMETIMES SKIN', '*NUMBERS TO CONTROL'], 'cells_steel'))],
 'n2b': [(3, Q(['ONE WRONG NUMBER,', '*AND NOBODY MOVES.'], 'hall_doors'))],
 'n2c': [(4, Q(['EVERY WALK YOU TAKE', '*IS ONE SOMEBODY ELSE ALLOWED.'], 'esp_long'))],
 'n3': [(2, LST('THE CELL', ['A BUNK BED · BOLTED DOWN', 'A STEEL TOILET-SINK', 'A SHELF OR A DESK', '*ANOTHER GROWN MAN'], 'bunk_cell'))],
 'n3b': [(2, LST('CELL RULES', ['TURN AWAY · THE TOILET', 'DON’T SIT ON HIS BUNK', 'DON’T TOUCH HIS PROPERTY', '*DON’T READ HIS PAPERWORK'], 'bunk_bw'))],
 'n3c': [(4, Q(['A WHOLE LIFE', '*IN ONE PLASTIC TUB.'], 'lockers'))],
 'n3d': [(4, Q(['NOT THE VIOLENCE.', '*THE NOISE.'], 'tiers_c'))],
 'n3f': [(3, LST('THEY LOOK FOR', ['WEAPONS', 'DRUGS', 'PHONES', '*HOMEMADE ALCOHOL'], 'mattress_hall'))],
 'n4': [(3, TT('5 AM', 'BREAKFAST · IN SOME PRISONS', 260, 'chow_tables'))],
 'n4b': [(1, TT('10–20 MIN', 'TO EAT · IN MANY PRISONS', 230, 'kitchen_bw')), (4, Q(['SIT IN THE WRONG PLACE,', '*SOMEBODY WILL TELL YOU.'], 'hall_e'))],
 'n4c': [(3, Q(['NOTHING IS FREE.', '*A GIFT CAN BECOME A DEBT.'], 'esp_c3'))],
 'n4d': [(2, DOC('THE APPEAL · COMMISSARY PRICES · 2024', ['ONE PACKAGE OF RAMEN · TENNESSEE PRISONS · ~42 CENTS', '*FLORIDA PRISONS · $1.06', 'OUTSIDE · IN BULK · 30 CENTS OR LESS']))],
 'n4e': [(3, LST('PRISON MONEY', ['RAMEN', 'STAMPS', '*COFFEE'], 'stamps_row'))],
 'n5': [(4, Q(['FOR A FEW HOURS,', '*YOU CAN SEE THE SKY.'], 'yard_shadow'))],
 'n5b': [(4, TT('584', 'CELL PHONES FOUND · TEXAS · SEARCH OF ALL 100 PRISONS · 2023', 300, 'fence_city'))],
 'n5c': [(3, LST('WHEN IT STARTS', ['THE ALARM', 'EVERYBODY DROPS', 'FACE DOWN · HANDS OUT', '*DON’T GET UP'], 'yard_wall'))],
 'n5d': [(4, Q(['IF THE YARD', '*OPENS TOMORROW AT ALL.'], 'fence_yard'))],
 'n6': [(3, LST('PRISON JOBS', ['KITCHEN · LAUNDRY', 'JANITOR · BARBER', 'MAINTENANCE', '*FACTORIES · LICENSE PLATES'], 'laundry_room'))],
 'n6b': [(1, DOC('CAPTIVE LABOR · ACLU & UCHICAGO GHRC · 2022', ['REGULAR JOBS · 13 TO 52 CENTS AN HOUR · AVERAGE', 'INDUSTRY JOBS · MOSTLY UNDER $1.50', '*7 STATES PAY NOTHING FOR MOST WORK'])),
         (5, LST('PAY NOTHING FOR MOST JOBS', ['ALABAMA · ARKANSAS', 'FLORIDA · GEORGIA', 'MISSISSIPPI', '*SOUTH CAROLINA · TEXAS'], 'plate_old'))],
 'n6c': [(1, TT('70%', 'OF WORKERS SURVEYED · CAN’T AFFORD BASICS · ACLU 2022', 280, 'sew_dark')), (4, TT('3+ HOURS', 'OF WORK AT 30 CENTS AN HOUR · ONE $1.06 RAMEN', 220, 'ramen_top'))],
 'n6d': [(1, TT('ANGOLA', 'LOUISIANA STATE PENITENTIARY', 250, 'angola_aer')),
         (4, DOC('THE FARM LINE · PER LAWSUITS & REPORTING', ['FIRST 3 YEARS · NO PAY', 'THEN ABOUT 2 TO 4 CENTS AN HOUR', '*2026 · A FEDERAL JUDGE RULES FOR THE STATE']))],
 'n6e': [(3, TT('11 CENTS', 'PER MINUTE · FCC CAP FOR PRISON CALLS · 2025', 220, 'pay_phone'))],
 'n7': [(3, Q(['A FIGHT. A WEAPON.', '*AND EVERYTHING STOPS.'], 'lock_bars'))],
 'n7b': [(3, LST('ON LOCKDOWN', ['NO YARD', 'NO JOBS · NO VISITS', 'A SACK LUNCH IN THE CELL', '*FEWER SHOWERS'], 'sack'))],
 'n7c': [(1, TT('100', 'TEXAS PRISONS · SYSTEMWIDE LOCKDOWN · SEPT 2023', 300, 'tx_holliday')), (4, TT('16', 'PRISONERS KILLED BY PRISONERS · THAT YEAR · PER TDCJ', 300, 'tx_walls'))],
 'n7d': [(1, TT('2/3+', 'OF TEXAS PRISONS · NO A/C IN MOST LIVING AREAS', 260, 'thermo')), (5, Q(['IT DOESN’T GO AWAY.', '*IT BUILDS.'], 'fan_ceiling'))],
 'n7e': [(2, TT('12', 'HOMICIDES PER 100,000 · STATE PRISONS · 2019 · BJS', 300, 'esp_c2'))],
 'n7f': [(3, LST('WHEN IT LIFTS', ['CHOW', 'SHOWERS', 'THE YARD', '*VISITS · LAST'], 'visit_old'))],
 'n8': [(3, Q(['THE LIGHTS GO DIM.', '*NEVER DARK.'], 'hall_dark'))],
 'n8b': [(4, Q(['YOUR KIDS GROW UP', '*IN PHOTOGRAPHS.'], 'letter_old'))],
 'n8c': [(3, LST('MAKING TIME MOVE', ['A CALENDAR ON THE WALL', 'BOOKS', 'A DEGREE · THE LAW', '*PRAYER'], 'calendar'))],
 'n8d': [(4, Q(['THE SAME COUNT. THE SAME CELL.', '*FOR SOME, TWENTY YEARS.'], 'pr_night'))],
 'n9': [(2, LST('24 HOURS · MAX SECURITY', ['A COUNT BEFORE DAWN', 'TWO MEN · ~80 SQ FT', '10 MINUTES TO EAT', 'A JOB FOR PENNIES', '*A LOCKDOWN · THE NIGHT'], 'tower_bw'))],
 'n10': [(1, X('title', title='TELL ME IN THE COMMENTS', sub='COULD YOU DO ONE DAY?', size=120, w=2, bgimg=I('tower2')))],
}
CH_BG = {'c1': ('THE COUNT', 'tiers_long'), 'c2': ('THE CELL', 'bunk_cell'), 'c3': ('CHOW', 'chow_tables'), 'c4': ('THE YARD', 'fence_yard'),
         'c5': ('THE JOB', 'laundry_room'), 'c6': ('LOCKDOWN', 'lock_bars'), 'c7': ('LIGHTS OUT', 'alc_night')}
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
MUSIC = [('n0', 'Lightless Dawn', 0.12), ('c2', 'Investigations', 0.12), ('c3', 'Night Vigil', 0.12), ('c4', 'Gathering Darkness', 0.12), ('c5', 'Dark Times', 0.12), ('c6', 'Unseen Horrors', 0.12), ('c7', 'Ossuary 6 - Air', 0.12)]
PHOTO_SAT = 0.45
