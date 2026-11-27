"""Bounded compiler for absorption or return of the same (3m-1,m) pair."""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import json
import sys
from fractions import Fraction
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from three_runs import replay, require
from arithmetic import affine
from absorbing_returns import DRIVER, UPPER, GUARDS

def run(depth=15):
    active = [(0, 3, -1, 1, 0, '', '')]
    terminals = []
    counts = []
    for t in range(depth):
        nxt = []
        absorbed = returned = 0
        for res, au, bu, al, bl, wu, wl in active:
            for bit in (0, 1):
                z = res + bit * 2 ** t
                require((au * z + bu) % 2 ** t == (al * z + bl) % 2 ** t == 0, 'nonintegral prefix')
                pu = (au * z + bu) // 2 ** t % 2
                pl = (al * z + bl) // 2 ** t % 2
                an = au * (3 if pu else 1)
                bn = bu * (3 if pu else 1) + (2 ** t if pu else 0)
                cn = al * (3 if pl else 1)
                dn = bl * (3 if pl else 1) + (2 ** t if pl else 0)
                un = wu + ('O' if pu else 'E')
                ln = wl + ('O' if pl else 'E')
                mod = 2 ** (t + 1)
                kind = 'absorb' if (an, bn) == (cn, dn) else 'return' if an == 3 * cn and bn == 3 * dn - mod else None
                if kind is None:
                    nxt.append((z, an, bn, cn, dn, un, ln))
                    continue
                m = z or mod
                for m0 in [m, m + mod]:
                    u = replay(3 * m0 - 1, un)[-1]
                    l = replay(m0, ln)[-1]
                    require(u == (l if kind == 'absorb' else 3 * l - 1), 'terminal native identity')
                rec = {'kind': kind, 'clock': t + 1, 'residue': z, 'modulus': mod, 'upper_word': un, 'lower_word': ln, 'driver_affine': [cn, dn, mod]}
                if kind == 'return':
                    returned += 1
                    rec['driver_slope'] = 'contracting' if cn < mod else 'expanding'
                    rec['first_positive_input'] = m
                    rec['first_input_drift_numerator'] = (cn - mod) * m + dn
                else:
                    absorbed += 1
                terminals.append(rec)
        active = nxt
        stopped = sum((Fraction(1, a['modulus']) for a in terminals))
        require(stopped + Fraction(len(active), 2 ** (t + 1)) == 1, 'partition mass')
        counts.append({'clock': t + 1, 'new_absorbers': absorbed, 'new_returns': returned, 'residual_cylinders': len(active), 'residual_modulus': 2 ** (t + 1)})
    first = next((r for r in terminals if r['kind'] == 'return'))
    require(first['residue'] == 1 and first['modulus'] == 4 and (first['upper_word'] == 'EO') and (first['lower_word'] == 'OE') and (first['driver_affine'] == [3, 1, 4]), 'short return')
    require(replay(2, 'EO')[-1] == 2 and replay(1, 'OE')[-1] == 1, 'terminal phase')
    returning = [r for r in terminals if r['kind'] == 'return']
    summary = {'depth': depth, 'counts': counts, 'minimal_absorbers': sum((r['kind'] == 'absorb' for r in terminals)), 'minimal_returns': len(returning), 'contracting_returns': sum((r['driver_slope'] == 'contracting' for r in returning)), 'expanding_returns': sum((r['driver_slope'] == 'expanding' for r in returning)), 'residual_numerator': len(active), 'residual_denominator': 2 ** depth}
    return {'summary': summary, 'terminals': terminals, 'residual_residues': [r[0] for r in active]}

def main():
    result = run()
    long_returns = []
    for upper, lower, guard in zip(UPPER, DRIVER, GUARDS):
        hits = []
        for t in range(1, len(upper) + 1):
            au, bu, du = affine(upper[:t])
            al, bl, dl = affine(lower[:t])
            require(du == dl, 'unequal return prefix clocks')
            if (3 * au, bu - au) == (al, bl):
                hits.append([t, 'absorb'])
            if au == al and bu - au == 3 * bl - du:
                hits.append([t, 'return'])
        require(hits == [[22, 'return']], 'earlier event in held return')
        au, bu, du = affine(upper)
        al, bl, dl = affine(lower)
        require(al > dl and bl > 0, 'held first return is not expanding')
        for m in [guard, guard + 2 ** 22]:
            u = replay(3 * m - 1, upper)[-1]
            l = replay(m, lower)[-1]
            require(u == 3 * l - 1 and l > m, 'expanding native first return')
        long_returns.append({'guard': guard, 'modulus': 2 ** 22, 'upper_word': upper, 'lower_word': lower, 'first_event': hits[0], 'driver_affine': [al, bl, dl]})
    result['expanding_first_return_counterexamples'] = long_returns
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'summary': result['summary'], 'expanding_first_returns': long_returns}, indent=2))
if __name__ == '__main__':
    main()
