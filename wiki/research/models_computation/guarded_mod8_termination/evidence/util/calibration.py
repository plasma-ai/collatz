"""Replay all calibration certificates, unlabelled and prefix mod 16.

Pure Python exact matrix arithmetic; no solver, pickle reader, or subprocess.
Every removal stage is checked against the actual remaining rules. The YAH
Lemma 3.15 remainder is then checked by a strictly monotone natural scalar
interpretation of the reversed remainder. Expected runtime: under 10 seconds.
"""
import json
from pathlib import Path
import check
import srs

def freeze_rule(rule):
    return tuple((tuple((tuple(symbol) for symbol in side)) for side in rule))

def remainder(groups, removed_group):
    rev = srs.reverse_system(groups) if removed_group == 'B' else groups
    rules = [r for rr in rev.values() for r in rr]
    interp = {}
    for sym in srs.alphabet(rev):
        name = sym[0]
        if removed_group == 'B':
            a, b = (2, 1) if name in 'ft' else (2, 0) if name in '012' else (1, 0)
        else:
            a, b = (1, 1) if name in 'ftL' else (4, 0) if name in '012' else (1, 0)
        interp[sym] = [[a, b], [0, 1]]
    ok, done = check.check_natural(interp, rules, rules, 'ext')
    if not (ok and len(done) == len(rules)):
        raise RuntimeError(('remainder', ok, done))
    return len(rules)

def run():
    certificates = json.loads((Path(__file__).resolve().parents[1] / 'assets/calibration.json').read_text())
    if not len(certificates) == 7:
        raise RuntimeError('Failed mathematical condition: len(certificates) == 7')
    expected = {'even4-no0': ('CEven4', ['ffR'], 'B', 'arctic'), 'even4-no2': ('CEven4', ['tfR'], 'B', 'arctic'), 'odd4-no1': ('TOdd4', ['ftR'], 'B', 'arctic'), 'odd4-no3': ('TOdd4', ['ttR'], 'B', 'arctic'), 'odd8-no3': ('TOdd8', ['fttR'], 'D', 'arctic'), 'odd8-no15': ('TOdd8', ['fftR', 'tftR'], 'D', 'natural'), 'odd8-no17': ('TOdd8', ['fftR', 'tttR'], 'D', 'natural')}
    if not {c['name'] for c in certificates} == set(expected):
        raise RuntimeError("Failed mathematical condition: {c['name'] for c in certificates} == set(expected)")
    for cert in certificates:
        name, mode = (cert['name'], cert['mode'])
        if not (cert['system'], cert['drop'], mode, cert['kind']) == expected[name]:
            raise RuntimeError("Failed mathematical condition: (cert['system'], cert['drop'], mode, cert['kind']) == expected[name]")
        for modulus in (1, 16):
            original = srs.system(cert['system'], cert['drop'])
            cur = srs.unlabel_system(original) if modulus == 1 else srs.label_system(original, modulus)
            if mode == 'D':
                cur = srs.reverse_system(cur)
            counts = []
            for stage in cert['stages']:
                if not (stage['cfg'][0] == cert['kind'] and stage['cfg'][1] == 'top'):
                    raise RuntimeError("Failed mathematical condition: stage['cfg'][0] == cert['kind'] and stage['cfg'][1] == 'top'")
                raw = {tuple(e['symbol']): e['matrix'] for e in stage['matrices']}
                interp = {sym: raw[sym[0], None] for sym in srs.alphabet(cur)}
                removed = {freeze_rule(rule) for rule in stage['removed']}
                selected = [r for r in cur[mode] if tuple((tuple(((s[0], None) for s in side)) for side in r)) in removed]
                if not selected:
                    raise RuntimeError('Failed mathematical condition: selected')
                rules = [r for rr in cur.values() for r in rr]
                checker = check.check_arctic if cert['kind'] == 'arctic' else check.check_natural
                ok, done = checker(interp, rules, selected, 'top')
                if not (ok and set(done) == set(selected)):
                    raise RuntimeError((name, modulus, ok, done))
                done = set(done)
                cur[mode] = [r for r in cur[mode] if r not in done]
                counts.append(len(done))
            if not not cur[mode]:
                raise RuntimeError((name, modulus, 'incomplete removal'))
            rest = sum(map(len, cur.values()))
            if cert['rest']:
                for stage in cert['rest']:
                    if not stage['cfg'][1] == 'ext':
                        raise RuntimeError("Failed mathematical condition: stage['cfg'][1] == 'ext'")
                    raw = {tuple(e['symbol']): e['matrix'] for e in stage['matrices']}
                    interp = {sym: raw[sym[0], None] for sym in srs.alphabet(cur)}
                    removed = {freeze_rule(rule) for rule in stage['removed']}
                    rules = [r for rr in cur.values() for r in rr]
                    selected = [r for r in rules if tuple((tuple(((s[0], None) for s in side)) for side in r)) in removed]
                    checker = check.check_arctic if stage['cfg'][0] == 'arctic' else check.check_natural
                    ok, done = checker(interp, rules, selected, 'ext')
                    if not (ok and set(done) == set(selected) and done):
                        raise RuntimeError('Failed mathematical condition: ok and set(done) == set(selected) and done')
                    done = set(done)
                    cur = {g: [r for r in rr if r not in done] for g, rr in cur.items()}
                if not not any(cur.values()):
                    raise RuntimeError((name, modulus, 'incomplete remainder'))
            else:
                if not (name == 'odd8-no17' and mode == 'D'):
                    raise RuntimeError("Failed mathematical condition: name == 'odd8-no17' and mode == 'D'")
                remainder(cur, mode)
            print(f"{name}: M={modulus}, {cert['kind']}, {mode}, removed={counts}, strict remainder={rest}: PASS")
    print('calibration: 7 systems x 2 labellings PASS, including both natural variants.')
if __name__ == '__main__':
    run()
