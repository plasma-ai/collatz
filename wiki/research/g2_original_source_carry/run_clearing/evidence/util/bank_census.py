"""Exact original-bank census and absorbing positive-reference wedge.

All 33 sources share one fixed positive input. Full D at selected cuts is
computed with the held exact universal cutoff, not an arbitrary trace cap.
"""
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
import json
from original_sources import I, J, req, literal, height, d, fullD, controls, floor_check
from run_transport import advance, power

OUT = Path(__file__).resolve().parents[1] / 'output'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
g = F(9, 8)


def in_wedge(e, R, p):
    return R >= 0 if p == -6 else R/power(e) >= F(8, 9)


def main():
    # Nonnegative R alone is not the I-side invariant. This genuine positive
    # paired cut lies outside the wedge and returns to R=-1 in one I block.
    ne, NB, np, ww, _ = advance(2, F(2), -4, 1)
    xx, yy = literal(44, I), literal(219, ww)
    req(NB+1 == -1 and yy == NB+1+power(ne)*(xx-np)/2,
        'positive-reference-only countertest')
    weak_counter = dict(input_z=44, source_z=219, e=2, R=3, p=-4,
                        run=1, next_R=str(NB+1))
    base = json.loads((ASSETS/'original_bank.json').read_text())
    Z, k, h, seq = int(base['input_z']), base['k'], base['h'], base['seq']
    from original_sources import lift
    head = I*k+J*h+''.join((I if j%2 == 0 else J)*r for j,r in enumerate(seq))+I
    req(Z == lift(head, 1), 'retained original equals the specified positive lift')
    M = (Z+4)//2**(k+1)
    stride = 2**(2*k+3*h)
    X0 = literal(Z, I*k+J*h)
    output = []
    for c in range(0, -33, -1):
        Mc = M+c*stride
        req(Mc > 1 and d(Mc) == 2*k and height(Mc) < height(Z), 'original bank price')
        Y = literal(Mc, '1'*(2*k)+'0'+'1'*(3*h-1))
        e, R, p, t = h-1, F(3**(h-1)*(1+3**(2*k+2*h)*c)), -4, 0
        X = X0
        req(Y == R+power(e)*(X-p)/2, 'literal initial affine state')
        absorbed = 0 if in_wedge(e, R, p) else None
        negative = []
        rows = []
        S, W = F(0), F(0)
        theta0 = R/power(e)
        for i, r in enumerate(seq, 1):
            ne, NB, np, word, C = advance(e, R-1, p, r)
            lam = F(3**word.count('1'), 8**r)
            H = C+1-lam*R
            req(H >= 0, 'literal positive native deposits')
            newQ = power(ne)*g**(t+r)
            S += F(np-p, 2)/g**(t+r)
            W += H/newQ
            X = literal(X, (I if p == -4 else J)*r)
            Y = literal(Y, word)
            e, R, p, t = ne, NB+1, np, t+r
            req(Y == R+power(e)*(X-p)/2, 'same original source at each run')
            theta = R/newQ
            req(theta == theta0+S+W, 'same-bank normalized deposits')
            if absorbed is not None:
                req(R >= 0 and in_wedge(e, R, p), 'absorbing wedge survives')
            elif in_wedge(e, R, p):
                absorbed = i
            if R < 0:
                negative.append(i)
            row = dict(run=i, input_clock=3*(k+h+t), source_clock=2*k+3*h+3*t,
                       e=e, B=str(R-1), p=p, Qbar=str(newQ), theta=str(theta),
                       source_z=str(Y), negative=R < 0, wedge=in_wedge(e, R, p))
            if i == absorbed or i == len(seq):
                row['complete_D'] = fullD(Y)
            rows.append(row)
        output.append(dict(c=c, original_z=str(Mc), absorbed_at=absorbed,
                           negative_runs=negative, rows=rows))
        print('c', c, 'absorbed', absorbed, 'negative runs', len(negative),
              'final e', e, 'final D', rows[-1]['complete_D'], flush=True)
    classes = defaultdict(list)
    for member in output:
        classes[member['rows'][-1]['source_z']].append(member['c'])
    expected_entries = [25,41,25,33,37,34,43,44,46,34,40,23,42,42,36,29,
                        34,31,43,29,40,36,50,50,43,40,25,29,40,47,34,42]
    req([m['absorbed_at'] for m in output[1:]] == expected_entries,
        'exact absorption times for the 32 lower originals')
    req(all(m['negative_runs'] == list(range(1,m['absorbed_at'])) for m in output[1:]),
        'all earlier run endpoints are negative')
    expected_classes = [{0}, {-1,-3,-4,-5,-6,-10,-12,-15,-16,-17,-20,-22,-27,-28,-31},
                        {-2,-8,-11,-13,-14,-21,-26,-29,-32}, {-7,-9,-19,-25,-30},
                        {-18}, {-23,-24}]
    req({frozenset(v) for v in classes.values()} == {frozenset(v) for v in expected_classes},
        'six exact same-clock future classes')
    req({m['rows'][-1]['complete_D'] for m in output} == {3,5,6,7,12,18},
        'complete endpoint depth range')
    req(Z.bit_length() == 736 and fullD(Z) == 6, 'complete original size and depth')
    req(all(F(output[0]['rows'][j]['theta']) <= F(m['rows'][j]['theta'])
            for j in range(49,80) for m in output), 'stripped source minimizes theta on runs 50 through 80')
    S, blocks = F(0), 0
    previous = min(F(1+3**(2*k+2*h)*m['c']) for m in output)
    debt = []
    for j, r in enumerate(seq):
        blocks += r
        S += (-1 if j % 2 == 0 else 1)/g**blocks
        winner = min(output, key=lambda m: F(m['rows'][j]['theta']))
        value = F(winner['rows'][j]['theta'])-S
        req(value >= previous, 'monotone minimum bank deposit potential')
        debt.append(dict(run=j+1, c=winner['c'], value=str(value),
                         theta=str(F(winner['rows'][j]['theta']))))
        previous = value
    head = I*k+J*h+''.join((I if j % 2 == 0 else J)*r for j, r in enumerate(seq))
    head += I
    original_floor = floor_check(Z, head)
    req(original_floor, 'complete original J9 floor throughout the head')
    cycles, residuals = controls()
    result = dict(input_z=str(Z), k=k, h=h, runs=seq,
                  input_complete_D=fullD(Z), original_bank=output,
                  original_head_floor=original_floor,
                  same_clock_classes=list(classes.values()),
                  minimum_deposit_potential=debt,
                  positive_reference_countertest=weak_counter,
                  cycles=cycles, control_residuals=residuals,
                  scope='One fixed finite positive input; no infinite supplier or minimum premise is asserted.')
    (OUT/'bank_census.json').write_text(json.dumps(result, indent=2)+'\n')
    print('all assertions passed; input bits', Z.bit_length(), 'input full D', result['input_complete_D'])


if __name__ == '__main__':
    main()
