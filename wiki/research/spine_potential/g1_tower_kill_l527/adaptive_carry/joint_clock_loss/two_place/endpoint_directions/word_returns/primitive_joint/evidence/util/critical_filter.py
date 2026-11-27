"""Bounded falsification test for SMI, not a supplier or an actual-word claim.

The phase-feasible relaxation is checked before comparing scores. Initial
phase is always four. Actual word membership is independently checked on
each retained candidate. Keeping d_next=2 is a restriction of this search.
"""
from local_checks import require, OUT
from pathlib import Path
import importlib.util
import json
import math
import phase_filter as ph

def member(m, z, D, K, C, zp, G, o, w, mp):
    x = 3 ** z * m - 1
    odd = 0
    for t in range(G):
        bit = x & 1
        if (t == 0 or t == G - 1) and bit:
            return False
        odd += bit
        x = (3 * x + 1) // 2 if bit else x // 2
    return x + 1 == 4 * 3 ** w * mp and odd == o and (zp == 2 + w)

def run():
    beam = [(-math.log2(M + 1), 0, 0, M, 4, M, (), True) for M in range(1, 128) if math.gcd(M, 6) == 1]
    records = []
    for j in range(1, 9):
        cand = {}
        scanned = arithmetic = phase_ok = word_ok = 0
        for loss, N, S, m, z, M, path, actual in beam:
            for K in range(200, 321):
                den = 1 << K
                for D in range(4, min(640, z + K - 4) + 1):
                    scanned += 1
                    top = ph.P3[D] * m
                    C = -top % den
                    if not C or C % 3 == 0 or C.bit_length() > math.floor(0.951 * K) + 1:
                        continue
                    if C ** 1000 > 1 << 951 * K:
                        continue
                    mp = (top + C) // den
                    if math.gcd(mp, 6) != 1:
                        continue
                    arithmetic += 1
                    P = ph.phase(z, D, K, C)
                    if P is None:
                        continue
                    phase_ok += 1
                    zp, G, o, w = P
                    actual_edge = member(m, z, D, K, C, zp, G, o, w, mp)
                    word_ok += actual_edge
                    row = (loss + K - math.log2(C), N + K, S + D, mp, zp, M, path + ((D, K, C, z, zp, G, o, w, mp, actual_edge),), actual and actual_edge)
                    ent = j * math.log2(math.e * row[1] / j)
                    score = row[0] / ent
                    key = (mp, zp)
                    if key not in cand or score > cand[key][0]:
                        cand[key] = (score, row)
        record = dict(length=j, scanned=scanned, arithmetic_floor_edges=arithmetic, phase_feasible_edges=phase_ok, word_member_edges=word_ok)
        if not cand:
            record['exhausted'] = True
            records.append(record)
            break
        chosen = sorted(cand.values(), key=lambda p: p[0], reverse=True)[:12]
        beam = [r for score, r in chosen]
        score, row = chosen[0]
        record.update(score=score, N=row[1], S=row[2], source=row[5], original_phase=4, all_actual=row[7], path=row[6])
        records.append(record)
        print('length', j, 'score', score, 'retained', len(beam), 'actual', row[7], flush=True)
    output = dict(scope='K=200..320, D=4..min(640,zeta+K-4), width=12, length<=8; fixed zeta0=4, M<=127', score_definition='(N-sum(log2 C)-log2(M+1))/(j log2(e N/j)); eps=B=0', rows=records)
    (OUT / 'critical_filter.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps(records[-1]), flush=True)
if __name__ == '__main__':
    run()
