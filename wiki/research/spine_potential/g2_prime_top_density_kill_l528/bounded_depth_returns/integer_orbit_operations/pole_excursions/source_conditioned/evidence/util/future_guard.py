"""Attack the full future at a paid 9/16 cycle-trade endpoint.

The input tail 1111(011)^h has negative rational center -25/9;
the local output center is -2, then -1.  The positive histories below
keep one original input and one inverse-paid ordinary source each.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from .paid_chain import trajectory
from .arithmetic import data, need, residue, step
from .cycle_payment import U, V, full_depth

HERE = Path(__file__).resolve().parents[1] / 'output'


def main():
    a, pre = -225, ''
    for _ in range(29):
        pre += str(a & 1)
        a = step(a)
    prefix = '1'*7+pre
    q = len(prefix)
    _, O0, _ = data(prefix)
    P0 = F(3**O0, 2**q)
    cases = []
    for k, h in ((2, 16), (4, 32), (8, 64), (16, 128)):
        w = prefix+U*k+'1111'+V*h+'11111'
        n = residue(w)+(1 << len(w))
        t = q+11*k
        vals, D, info = trajectory(n, [q, t])
        x0, x = vals[q][0], vals[t][0]
        j = 7*k//2
        num, den = 9*3**(7*k-2*j)*(x0+17), 16*2**(11*k-3*j)
        need(num % den == 0 and (x+1) % 16 == 0, 'ordinary divisions')
        m, y = num//den-10, 9*((x+1)//16)-1
        need(0 < m < n, 'original smaller source')
        z = m
        for bit in V*j:
            need(z & 1 == int(bit), 'literal paid inverse history')
            z = step(z)
        need(z == y, 'paid output endpoint')
        need(y % 2 == 0, 'first output even')
        first = step(y)
        depth = ((first+1) & -(first+1)).bit_length()-1
        need(depth == 3*h-1, 'forced long output burst')
        Dy, at, H = full_depth(y)
        need(Dy >= 9*h-5, 'whole future output lower bound')
        need(D[t] == 12 and vals[t][2] == 4, 'complete input pd guard')
        C = F(9, 16)*P0*F(1, 2)**(k//2)
        px, py = F(3**vals[t][1], 2**t), F(9, 8)**j
        need(C == F(9, 16)*px/py and C < F(9, 10), 'full original source cost')
        need(F(y+1)/py == C*F(x+1)/px, 'full completion cost')
        p = 1
        for s, bit in enumerate(w, 1):
            if bit == '1':
                p *= 3
            need(p.bit_length() > s, 'paid input prefix')
        row = dict(k=k, h=h, input_word=w, original_input=str(n),
                   original_output=str(m), original_input_cut=t,
                   original_output_cut=3*j, input_depth=4,
                   full_input_envelope=D[t], full_output_envelope=Dy,
                   output_depth_after_one=depth, normalized_cost=str(C),
                   output_peak=at, output_cutoff=H, input_trajectory=info)
        cases.append(row)
        print(json.dumps(dict(k=k, h=h, input_bits=n.bit_length(),
                              full_input_D=D[t], full_output_D=Dy,
                              input_cut=t, output_cut=3*j,
                              normalized_cost=str(C))), flush=True)
    (HERE/'future_guard.json').write_text(json.dumps(cases, indent=2)+'\n')


if __name__ == '__main__':
    main()
