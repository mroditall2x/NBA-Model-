"""python3 test_morning_lock.py  -> checks the promises of morning_lock.py on made-up picks in a temp folder"""
import os, json, tempfile, datetime as dt, pandas as pd, morning_lock as M
UTC = dt.timezone.utc
am, pm, pre = (dt.datetime(2026, 12, 28, h, 30, tzinfo=UTC) for h in (14, 20, 23))
post = dt.datetime(2026, 12, 29, 2, 0, tzinfo=UTC); TIP = '2026-12-29T00:40:00Z'
def pick(pl, side='More', gap=0.5, line=5.5, price=105, edge=.08, stat='RA', mn=30):
    return dict(game='A@B', team='A', player=pl, stat=stat, tier='even', line=line, side=side, p=.51, price=price, min=mn, gap=gap, model=.58, edge_be=edge)
def board(pl, line=5.5, model=.58, mn=30, side='More'):
    return dict(game='A@B', team='A', player=pl, stat='RA', type='book line', line=line, side=side, model=model, min=mn)
with tempfile.TemporaryDirectory() as t:
    os.chdir(t); D = 'slate/1228'; os.makedirs(D)
    def put(card, bd, inj={}):
        pd.DataFrame(card).to_csv(f'{D}/card.csv', index=False); pd.DataFrame(bd).to_csv(f'{D}/board_all.csv', index=False)
        json.dump(inj, open(f'{D}/injuries_last.json', 'w')); return open(f'{D}/card.csv').read()
    json.dump({'games': [dict(away='A', home='B', commence=TIP)]}, open(f'{D}/lines.json', 'w'))
    json.dump({'A': dict(status='expected', starters=['Al One'])}, open(f'{D}/lineups.json', 'w'))
    get = lambda: pd.read_csv(f'{D}/morning_lock.csv')
    before = put([pick('Al One'), pick('Bo Two'), pick('Cy Under', side='Less'), pick('Di Gap', gap=3), pick('Ed NoGap', gap=None)], [board('Al One'), board('Bo Two')])
    M.run(D, am); P = get()
    assert dict(zip(P.player, P.group)) == {'Al One': 'lock', 'Bo Two': 'lock', 'Cy Under': 'watch', 'Di Gap': 'watch', 'Ed NoGap': 'watch'}
    assert open(f'{D}/card.csv').read() == before, 'live card changed'
    assert 'UNVERIFIED' in P.set_index('player').lineup['Bo Two'] and P.set_index('player').lineup['Al One'] == 'starter (expected)'
    assert P.set_index('player').note['Al One'] == 'still like it'
    # afternoon: Al dropped with fewer minutes, Bo ruled out, a new pick shows up too early to be a late add
    put([pick('Fay New', line=6.5)], [board('Al One', model=.45, mn=26), board('Bo Two')], {'Bo Two': dict(team='A', status='Out')})
    M.run(D, pm); P = get().set_index('player')
    assert list(P.group) == ['lock', 'lock', 'watch', 'watch', 'watch'] and P.line['Al One'] == 5.5 and P.price['Al One'] == 105
    assert P.note['Al One'] == 'like it less now: minutes 30 -> 26' and P.note['Bo Two'].startswith('OUT') and not P.on_card['Al One']
    # near tip: the new pick is a late add, posted once, then kept even after the card drops it; nothing is locked in the evening
    M.run(D, pre); assert get().set_index('player').group['Fay New'] == 'late'
    put([pick('Gus Last', price=-110)], [board('Al One', line=7.5)]); M.run(D, pre); P = get().set_index('player')
    assert len(P) == 7 and P.line['Fay New'] == 6.5 and P.note['Al One'] == 'line moved: line 5.5 -> 7.5'
    frozen = get(); put([pick('Hal Post')], [board('Al One')]); M.run(D, post); assert get().astype(str).equals(frozen.astype(str)), 'changed after tip'
    # grading: win, void, loss at the posted number; grading twice adds nothing; unfinished games are not logged
    M.grade('2026-12-28'); assert not os.path.exists(M.LOG)
    z = dict(game='A@B', team='A', PTS=0, AST=0, **{'3PM': 0}, STL=0, BLK=0)
    pd.DataFrame([dict(z, player='Al One', minutes=20, REB=6), dict(z, player='Bo Two', minutes=0, REB=0), dict(z, player='Fay New', minutes=20, REB=6)]).to_csv(f'{D}/espn_box.csv', index=False)
    M.grade('2026-12-28'); L = pd.read_csv(M.LOG).set_index('player'); n = len(L)
    assert (L.result['Al One'], L.units['Al One']) == ('Win', 1.05) and (L.result['Bo Two'], L.units['Bo Two']) == ('DNP', 0) and L.result['Fay New'] == 'Loss'
    M.grade('2026-12-28'); assert len(pd.read_csv(M.LOG)) == n
    # first build of the day after noon: no morning locks
    os.remove(f'{D}/morning_lock.csv'); put([pick('Al One')], [board('Al One')]); M.run(D, pm); assert not os.path.exists(f'{D}/morning_lock.csv')
    os.chdir('/')
print('ALL CHECKS PASSED')
