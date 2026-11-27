"""Ordinary negative-shadow fixtures and exact 11-to-3 cycle payment.

One original positive input is fixed for every row of each fixture.  Every
new inverse source is replayed; full forward depths use the ordinary cutoff.
The finite fixtures do not assert cofinal availability.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from .paid_chain import trajectory
from .arithmetic import data, need, residue, step

HERE = Path(__file__).resolve().parents[1] / 'output'
U, V = '11110111000', '011'


def full_depth(y):
    H = 13*(y+1).bit_length()
    best, at = 0, 0
    for s in range(H+1):
        d = ((y+1) & -(y+1)).bit_length()-1
        if 3*d-2*s > best:
            best, at = 3*d-2*s, s
        if y == 1:
            break
        y = step(y)
    return best, at, H


def main():
    shadow = -225
    pre = ''
    for t in range(29):
        pre += str(shadow & 1)
        shadow = step(shadow)
    need(shadow == -17, 'negative input anchor')
    need(data(U) == (11, 7, 2363), 'input cycle affine data')
    need(data(V) == (3, 2, 10), 'output cycle affine data')
    need(3**5 < 2**8, 'cycle exchange contraction')
    ramp = 7
    prefix = '1'*ramp+pre
    q = len(prefix)
    _, O0, _ = data(prefix)
    P0 = F(3**O0, 2**q)
    need(F(9, 16)*P0 < F(9, 10), 'complete original prefix paid at first cycle cut')
    out = []
    for r in (8, 16, 32, 64):
        word = prefix+U*r+'11111'
        n = residue(word)+(1 << len(word))
        need((n+1) % 32 == 0, 'original pole source guard')
        power_three = 1
        for t, b in enumerate(word, 1):
            if b == '1':
                power_three *= 3
            need(power_three.bit_length() > t, 'noncontracting input prefix')
        cuts = [q+11*k for k in range(r)]
        xs, Dx, xinfo = trajectory(n, cuts)
        x0 = xs[q][0]
        originals = []
        for p in (9, 17):
            m = p*((n+1)//32)-1
            ys, Dy, info = trajectory(m, cuts)
            rows = []
            for t in cuts:
                x, ox, dx = xs[t]
                y, oy, dy = ys[t]
                C = F(y+1, x+1)*F(3)**(ox-oy)
                rows.append(dict(t=t, depth=dy, full_envelope=Dy[t],
                                 cap_9_10=C <= F(9, 10),
                                 normalized_cost=str(C)))
            originals.append(dict(p=p, source=str(m), rows=rows,
                                  trajectory=info))
        exchanged = []
        for k, t in enumerate(cuts):
            x, ox, dx = xs[t]
            need((x+1) % 16 == 0, 'local depth-four pole guard')
            y = 9*((x+1)//16)-1
            j = (7*k)//2
            numerator = 9*3**(7*k-2*j)*(x0+17)
            denominator = 16*2**(11*k-3*j)
            need(numerator % denominator == 0, 'original inverse source integral')
            m = numerator//denominator-10
            need(0 < m < n, 'original inverse source contraction')
            z = m
            for b in V*j:
                need(z & 1 == int(b), 'literal inverse cycle word')
                z = step(z)
            need(z == y, 'inverse cycle endpoint')
            px, py = F(3**ox, 2**t), F(9, 8)**j
            C = F(9, 16)*px/py
            ratio = F(3**(7*k-2*j), 2**(11*k-3*j))
            expected = F(1, 2)**(k//2)*(F(3, 4) if k % 2 else 1)
            need(ratio == expected, 'maximal input-count-funded cycle trade')
            need(C == F(9, 16)*P0*ratio, 'original full normalized cost identity')
            need(C < F(9, 10), 'uniform full original payment')
            need(F(y+1)/py == C*F(x+1)/px, 'completion budget identity')
            need((m+10) % 2**(3*j) == 0 and m+10 >= 2**(3*j),
                 'pure-cycle original source lower bound')
            D, at, H = full_depth(y)
            exchanged.append(dict(k=k, input_cut=t, inverse_cycles=j, inverse_length=3*j,
                                  source=str(m), endpoint=str(y),
                                  input_depth=dx, full_input_envelope=Dx[t],
                                  full_output_envelope=D, output_peak=at,
                                  output_cutoff=H, normalized_cost=str(C),
                                  endpoint_bits=y.bit_length(),
                                  eligible_pd=Dx[t] == 3*dx == 12))
        result = dict(r=r, original_source=str(n), source_word=word,
                      input_trajectory=xinfo, input_prefix_paid=True,
                      old_originals=originals, new_inverse_sources=exchanged)
        out.append(result)
        print(json.dumps(dict(r=r, bits=n.bit_length(),
                              pd_cuts=sum(a['eligible_pd'] for a in exchanged),
                              inverse_passes=sum(a['eligible_pd'] and a['full_output_envelope'] <= 18 for a in exchanged),
                              maximum_new_depth=max(a['full_output_envelope'] for a in exchanged),
                              first_old_depths=[a['rows'][0]['full_envelope'] for a in originals],
                              first_new_depth=exchanged[0]['full_output_envelope'],
                              smallest_endpoint_bits=min(a['endpoint_bits'] for a in exchanged))), flush=True)
    (HERE/'cycle_payment.json').write_text(json.dumps(dict(
        input_word=U, inverse_output_word=V, ramp=ramp, original_prefix=prefix,
        prefix_multiplier=str(P0), local_slope='9/16',
        cycle_cost_ratio='2^-floor(k/2) times 3/4 if k is odd', fixtures=out), indent=2)+'\n')


if __name__ == '__main__':
    main()
