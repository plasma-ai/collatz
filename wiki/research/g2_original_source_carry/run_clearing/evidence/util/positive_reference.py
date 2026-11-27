"""Exact first tests of the alternating-kick repair, not infinite supply.

Checks the existing primitive recurrence against independently accumulated
positive deposits, and against literal fixed positive original pairs.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
from random import Random

from original_sources import I, J, req, lift, literal, height, controls
from run_transport import advance, power

OUT = Path(__file__).resolve().parents[1] / 'output'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
L = F(9, 8)


def check_path(seq, e0=0, actual=False):
    e, B, p, t = e0, power(e0)-1, -4, 0
    S = F(0)
    deposits = F(0)
    if actual:
        k, h = 18, e0+1
        word = I*k+J*h+''.join((I if j % 2 == 0 else J)*r for j, r in enumerate(seq))
        word += I if len(seq) % 2 == 0 else J
        Z = lift(word, 1)
        M = (Z+4)//2**(k+1)
        req((Z+4) % 2**(k+1) == 0 and height(M) < height(Z), 'original payment')
        X0 = X = literal(Z, I*k+J*h)
        Y = literal(M, '1'*(2*k)+'0'+'1'*(3*h-1))
        req(Y == B+1+power(e)*(X-p)/2, 'original initial state')
    minimum = F(1)
    maxR = B+1
    for j, r in enumerate(seq):
        ne, NB, np, w, C = advance(e, B, p, r)
        Qold = power(e)*L**t
        lam = F(1)
        H = F(0)
        for bit in w:
            if bit == '1':
                lam *= F(3, 2)
                H *= F(3, 2)
            else:
                lam /= 2
                H = (H+1)/2
        Qnew = power(ne)*L**(t+r)
        req(Qnew == Qold*lam, 'retained source gain')
        req(C+1 == lam*(B+1)+H and H >= 0, 'native shifted reference')
        sigma = (np-p)//2
        req(sigma == (-1 if j % 2 == 0 else 1), 'alternating switch')
        S += sigma/L**(t+r)
        deposits += H/Qnew
        theta = (NB+1)/Qnew
        req(theta == 1+S+deposits, 'exact normalized reference identity')
        req(-F(8, 9) <= S <= 0, 'alternating geometric bound')
        req(theta >= F(1, 9) and NB > -1, 'uniform positive reference')
        minimum = min(minimum, theta)
        maxR = max(maxR, NB+1)
        if actual:
            # Check the positive relative-carry obstruction at EVERY actual
            # paired letter, including conductor clearings inside runs.
            pp = F(p)
            aa = power(e)/2
            RR = B+1
            for u, v in zip((I if p == -4 else J)*r, w):
                X = literal(X, u)
                Y = literal(Y, v)
                pp = 3*pp/2 if u == '1' else (pp+1)/2
                aa *= F(3 if v == '1' else 1, 3 if u == '1' else 1)
                RR = 3*RR/2 if v == '1' else (RR+1)/2
                bb = RR-aa*pp
                req(Y == aa*X+bb and bb > 0, 'actual positive carry at every cut')
                req(bb/(aa*X) >= F(2, 9*(X0+6)), 'fixed-original carry floor')
            U = F(X-np)/L**(t+r)
            R = NB+1
            req(U == X0+4-2*S, 'exact paired input identity')
            req(Y == R+power(ne)*(X-np)/2, 'unchanged positive source')
            req(R < Y <= F(9, 2)*(X0+6)*R, 'source/reference comparison')
        e, B, p, t = ne, NB, np, t+r
    return dict(e=e, B=str(B), p=p, blocks=t, S=str(S),
                min_theta=str(minimum), max_R=str(maxR),
                Q=str(power(e)*L**t), original_bits=Z.bit_length() if actual else None)


def monotone_tree(seed, levels=40, rmax=12, cap=12000):
    e, B, p = 0, F(0), -4
    for r in seed:
        e, B, p, _, _ = advance(e, B, p, r)
    states = {(e, B, p): 1}
    out = []
    for depth in range(1, levels+1):
        nxt = {}
        edges = 0
        for (e, B, p), count in states.items():
            for r in range(1, rmax+1):
                ne, NB, np, w, _ = advance(e, B, p, r)
                if 3**w.count('1') >= 8**r:
                    key = (ne, NB, np)
                    nxt[key] = nxt.get(key, 0)+count
                    edges += 1
        out.append(dict(depth=depth, states=len(nxt), paths=sum(nxt.values()), edges=edges))
        if not nxt or len(nxt) > cap:
            break
        states = nxt
    return dict(seed=seed, levels=out, cap=cap, scope='exact until listed final depth only')


def main():
    # Countertest the product with an extra final switch factor.
    # This reachable J-run has no native even deposit, so the error is strict.
    ne, NB, np, w, C = advance(-2, -F(1, 9), -6, 1)
    lam = F(3**w.count('1'), 8)
    wrong = (C+1)/F(8, 9) * (C+1)/(NB+1)
    req(lam == F(27, 8) and wrong == F(243, 80) and lam > wrong,
        'counterexample to the extra final switch factor')
    count = 0
    for e0 in range(4):
        for seq in product(range(1, 5), repeat=5):
            check_path(seq, e0)
            count += 1
    rng = Random(5107)
    literal_rows = []
    for e0 in range(4):
        for _ in range(8):
            seq = [rng.randrange(1, 13) for _ in range(16)]
            literal_rows.append(dict(seq=seq, e0=e0, **check_path(seq, e0, True)))
    beam_data = json.loads((ASSETS/'original_bank.json').read_text())
    seq = beam_data['seq']
    beam_check = check_path(seq, actual=True)
    # The proposed no-loss-from-the-start test has no first move, for ANY r.
    no_first = monotone_tree([])
    req(no_first['levels'][0]['paths'] == 0, 'empty initial monotone tree')
    # Stronger repair: permit the known beam prefix as a transient, then
    # enumerate every no-loss continuation rather than keeping a beam.
    repaired = [monotone_tree(seq[:d], levels=12) for d in (10, 20)]
    cycles, residuals = controls()
    result = dict(exhaustive_paths=count, literal_pairs=literal_rows,
                  false_product=dict(gain=str(lam), proposed_bound=str(wrong)),
                  beam_pair=beam_check, first_monotone_test=no_first,
                  transient_monotone_tests=repaired, controls=cycles,
                  control_graph_residuals=residuals)
    (OUT/'positive_reference.json').write_text(json.dumps(result, indent=2)+'\n')
    print('exhaustive paths:', count, '; literal pairs:', len(literal_rows)+1, flush=True)
    print('initial no-loss tree:', no_first, flush=True)
    for row in repaired:
        print('transient', len(row['seed']), row['levels'], flush=True)
    print('all primitive, normalization, literal, price and comparison checks passed', flush=True)


if __name__ == '__main__':
    main()
