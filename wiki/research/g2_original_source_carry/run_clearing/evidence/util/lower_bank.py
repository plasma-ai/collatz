"""First tests of two repairs: fixed precision and original lower bank lifts.

Each bank member is fixed before the run. No intermediate shadow is a source.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from original_sources import I, J, req, lift, literal, height, d, fullD
from run_transport import advance, guard, power

OUT = Path(__file__).resolve().parents[1] / 'output'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
L = F(9, 8)


def constant_guard(bits):
    e, B, p, t = 0, F(0), -4, 0
    rows = []
    seq = []
    for j in range(12):
        g = guard(e, B, bits)
        r = g['r']+1
        seq.append(r)
        ne, NB, np, w, _ = advance(e, B, p, r)
        t += r
        rows.append(dict(r=r, e=ne, R=str(NB+1), A=g['A'], K=g['K'],
                         Q=str(power(ne)*L**t), theta=str((NB+1)/(power(ne)*L**t))))
        e, B, p = ne, NB, np
    return dict(bits=bits, seq=seq, rows=rows)


def bank(seq, k=18, h=1):
    prefix = I*k+J*h
    word = prefix+''.join((I if j % 2 == 0 else J)*r for j, r in enumerate(seq))
    word += I if len(seq) % 2 == 0 else J
    Z = lift(word, 1)
    M = (Z+4)//2**(k+1)
    stride = 2**(2*k+3*h)
    X0 = literal(Z, prefix)
    result = []
    for c in (0, -1, -2):
        Mc = M+c*stride
        req(Mc > 1 and d(Mc) == d(M) and height(Mc) < height(Z), 'original finite bank price')
        X = X0
        Y = literal(Mc, '1'*(2*k)+'0'+'1'*(3*h-1))
        e, p = h-1, -4
        theta0 = 1+3**(2*k+2*h)*c
        B = power(e)*theta0-1
        req(Y == B+1+power(e)*(X-p)/2, 'original bank coordinates')
        t = 0
        rows = []
        for r in seq:
            ne, NB, np, w, C = advance(e, B, p, r)
            X = literal(X, (I if p == -4 else J)*r)
            Y = literal(Y, w)
            t += r
            req(Y == NB+1+power(ne)*(X-np)/2, 'same bank member through every run')
            rows.append(dict(e=ne, R=str(NB+1), Q=str(power(ne)*L**t),
                             theta=str((NB+1)/(power(ne)*L**t)),
                             source_z=str(Y), signed_carry=str(NB+1-power(ne)*np/2)))
            e, B, p = ne, NB, np
        result.append(dict(c=c, original_z=str(Mc), initial_theta=str(theta0),
                           final_full_D=fullD(Y), rows=rows))
    return dict(input_z=str(Z), k=k, h=h, seq=seq, members=result)


def main():
    fixed = [constant_guard(j) for j in (0, 1, 2, 4)]
    beam = json.loads((ASSETS/'original_bank.json').read_text())['seq']
    banks = [bank(beam[:24]), bank(beam), bank(fixed[1]['seq']), bank([1, 2, 3, 4]*6, 2, 1)]
    result = dict(fixed_precision=fixed, original_bank=banks,
                  scope='Finite paired positive originals only; no infinite positive realizer is supplied.')
    (OUT/'lower_bank.json').write_text(json.dumps(result, indent=2)+'\n')
    for row in fixed:
        end = row['rows'][-1]
        print('fixed j', row['bits'], 'runs', row['seq'], 'e', end['e'],
              'Q<1', F(end['Q']) < 1, 'theta>1e6', F(end['theta']) > 10**6)
    for b in banks:
        print('bank', b['k'], b['seq'], [(m['c'], m['rows'][-1]['e'],
              sum(F(r['R']) < 0 for r in m['rows']),
              sum(F(r['signed_carry']) < 0 for r in m['rows']),
              m['final_full_D']) for m in b['members']])
    print('all original bank prices, guards, primitive conductors and fixed-source transports passed')


if __name__ == '__main__':
    main()
