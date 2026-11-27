"""Native paid cosets, with short consecutive-zero banks, on all three targets."""
from shared import OUTPUT, need
import json
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path
sys.dont_write_bytecode = True
HERE = OUTPUT
from arithmetic import pairs, form, block
from joint_selector import construct

def head_section(n, T, zero_count):
    z = n + 1
    pref = pairs(z, T + 24)
    local = pref[T:]
    a, E, y = local[0]
    e, power, b, K, _, _ = block(y)
    need(e >= zero_count and K == 1, 'e >= zero_count and K == 1')
    seed = [0] * (e + 2)
    seed[0] = 1 + power * b
    seed[e + 1] = -b
    circuit = [0] * (e + 2)
    circuit[e - zero_count] = 3
    circuit[e - zero_count + 1] = -1
    sf = [form(seed, local, j) for j in range(zero_count + 1)]
    df = [form(circuit, local, j) for j in range(zero_count + 1)]
    need(all((A % 2 and A * z + B == 0 for A, B in sf[:zero_count])), 'all((A % 2 and A * z + B == 0 for A, B in sf[:zero_count]))')
    need(df[:zero_count] == [(0, 0)] * zero_count, 'df[:zero_count] == [(0, 0)] * zero_count')
    R, delta = (sf[-1], df[-1])
    floor = T + e
    rv, dv = (R[0] * z + R[1], delta[0] * z + delta[1])
    need(rv % 2 ** floor == dv % 2 ** floor == 0, 'rv % 2 ** floor == dv % 2 ** floor == 0')
    H, M = (rv // 2 ** floor, dv // 2 ** floor)
    need(M == 2 * power * b - 1 and M % 2 and (delta[0] % 2 == 0), 'M == 2 * power * b - 1 and M % 2 and (delta[0] % 2 == 0)')
    J = R[0] * M - delta[0] * H
    need(J % 2, 'J % 2')
    return dict(T=T, zero_count=zero_count, e=e, y=y, seed=seed, circuit=circuit, seed_forms=sf, circuit_forms=df, floor=floor, H=H, M=M, determinant=J)

def main():
    cases = [dict(name='GE_9_8', n=3711083, words=('110', '101'), Ts=(0, 9, 18), zero_count=2, support=3, P=9, Q=8, C=F(6), K=F(63)), dict(name='GE_2187_2048', n=522352666377200204586374950511, words=('11110111000', '11110110100'), Ts=(44, 55, 88), zero_count=4, support=5, P=2187, Q=2048, C=F(2352, 139), K=F(27 * 2491, 139))]
    out = []
    for case in cases:
        n = case['n']
        z = n + 1
        length = len(case['words'][0])
        rows = []
        for T in case['Ts']:
            zero_count, support = (case['zero_count'], case['support'])
            head = head_section(n, T, zero_count)
            N = T + support + zero_count
            pref = pairs(z, N + 1)
            literal = ''.join(('0' if r[2] % 2 else '1' for r in pref[T:T + length]))
            complete = pairs(z, T + length)
            literal = ''.join(('0' if r[2] % 2 else '1' for r in complete[T:T + length]))
            need(literal == case['words'][0], "literal == case['words'][0]")
            g0 = gcd(*(pref[T + t + zero_count][0] for t in range(support + 1)))
            need(g0 == 3 ** zero_count * pref[T][0], 'g0 == 3 ** zero_count * pref[T][0]')
            r = construct(z, T, support, N, True, g0, zero_count)
            need(r['prescribed_content_survives'], "r['prescribed_content_survives']")
            need(F(pref[N][0] + pref[N][1], g0) <= case['K'], "F(pref[N][0] + pref[N][1], g0) <= case['K']")
            q = F(r['first_record']['Q'])
            need(q >= F(2 ** N, 1) / (case['K'] * r['paid_coset_price']), "q >= F(2 ** N, 1) / (case['K'] * r['paid_coset_price'])")
            r.update(head_section=head, y=pref[T][2], literal_word=literal, final_clock=N, quality_lower=F(2 ** N, 1) / (case['K'] * r['paid_coset_price']))
            rows.append(r)
        out.append(dict(case=case, rows=rows))
    (HERE / 'three_languages.json').write_text(json.dumps(out, indent=2, default=str) + '\n')
    print('PASS six native short-bank source-clock selectors; consecutive zeros, primitive contents, actual clocks and lower bounds; both exclusions OPEN')
if __name__ == '__main__':
    main()
