"""Test a phase-changing affine repair, then its next rational pole.

The map F(x)=(9x-247)/16 matches input center -17 to output center -25.
It repairs the -25/9 tail but the -1801/9 tail defeats its full depth.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from .paid_chain import trajectory
from .arithmetic import data, need, residue, step
from .cycle_payment import U

HERE = Path(__file__).resolve().parents[1] / 'output'
Z = '11101110001'


def affine(x):
    need((9*x-247) % 16 == 0, 'affine integer guard')
    return (9*x-247)//16


def prefix_word():
    a, w = -225, '1'*7
    for _ in range(29):
        w += str(a&1)
        a = step(a)
    return w


def general_data(w, q, c):
    carry, count = 0, 0
    for t, e in enumerate(w):
        if e == '1':
            count += 1
            carry = q*carry+c*2**t
    return q**count, 2**len(w), carry


def main():
    pre = prefix_word()
    q = len(pre)
    P0 = F(3**pre.count('1'), 2**q)
    need(data(Z) == (11, 7, 3475), 'rotated cycle word')
    repaired = []
    for f in json.loads((HERE/'future_guard.json').read_text()):
        n, k = int(f['original_input']), f['k']
        xs, Dx, _ = trajectory(n, [q, q+11*k])
        m = affine(xs[q][0])
        need(0 < m < n, 'same original source paid')
        ys, Dy, info = trajectory(m, [0, 11*k])
        z = m
        for bit in Z*k:
            need(z&1 == int(bit), 'literal phase-changing inverse word')
            z = step(z)
        need(z == affine(xs[q+11*k][0]), 'cycle intertwiner')
        px, py = P0*F(2187,2048)**k, F(2187,2048)**k
        need(F(z+1)/py == F(9,16)*P0*F(xs[q+11*k][0]+1)/px-F(15)/py,
             'full completion cost including negative gap')
        repaired.append(dict(k=k, h=f['h'], source=str(m),
                             output_full_depth=Dy[11*k], trajectory=info))
    center = F(-1801, 9)
    need(F(9*center-247,16) == -128, 'next output pole')
    seen, values, x = {}, [], center
    while x not in seen:
        seen[x] = len(values)
        values.append(x)
        x = (3*x+1)/2 if x.numerator&1 else x/2
    start = seen[x]
    tail_pre = ''.join(str(a.numerator&1) for a in values[:start])
    tail_cycle = ''.join(str(a.numerator&1) for a in values[start:])
    need(start == 22 and tail_cycle == Z, 'negative rational tail reaches -25 cycle')
    p, pmin = F(1), F(1)
    for a in values:
        p *= F(3,2) if a.numerator&1 else F(1,2)
        pmin = min(pmin,p)
    padding = 40
    need(P0*F(2187,2048)**padding*pmin >= 1, 'constant padding pays rational tail')
    bad = []
    for r in (32, 64, 128):
        word = pre+U*padding+tail_pre+tail_cycle*r+'11111'
        n = residue(word)+(1<<len(word))
        cuts = [q+11*k for k in range(padding)]
        xs, Dx, xinfo = trajectory(n, cuts)
        m = affine(xs[q][0])
        need(0 < m < n, 'fixed original companion')
        ys, Dy, yinfo = trajectory(m, [11*k for k in range(padding)])
        p3 = 1
        for t,e in enumerate(word,1):
            if e == '1':
                p3 *= 3
            need(p3.bit_length()>t, 'all input prefixes paid')
        rows = []
        for k,t in enumerate(cuts):
            need(xs[t][2] == 4 and Dx[t] == 12, 'global shallow pd cut')
            need(ys[11*k][0] == affine(xs[t][0]), 'same affine relation at cuts')
            px, py = P0*F(2187,2048)**k, F(2187,2048)**k
            C = (F(ys[11*k][0]+1)/py)/(F(xs[t][0]+1)/px)
            need(C < F(9,16)*P0 < F(9,10), 'whole original cap at every cut')
            need(Dy[11*k] >= 33*r-852+22*k, 'future burst lower bound')
            rows.append(dict(input_cut=t, output_cut=11*k,
                             input_full_D=Dx[t], output_full_D=Dy[11*k],
                             normalized_cost=str(C)))
        bad.append(dict(r=r, original_input=str(n), original_output=str(m),
                        word=word, input_trajectory=xinfo, output_trajectory=yinfo,
                        rows=rows))
        print(json.dumps(dict(r=r, bits=n.bit_length(), pd_cuts=len(rows),
                              minimum_output_D=min(a['output_full_D'] for a in rows),
                              lower_bound_at_first=33*r-852)), flush=True)
    controls = []
    for qq,cc in ((3,1),(3,-1),(5,1)):
        row = dict(multiplier=qq, additive=cc)
        for label,w,anchor in (('U',U,17),('V','011',10),('Z',Z,25)):
            A,B,C = general_data(w,qq,cc)
            row[label+'_anchor_residual'] = str(F(C+anchor*(B-A),B))
        controls.append(row)
    need(all(controls[0][x+'_anchor_residual']=='0' for x in ('U','V','Z')),
         'ternary positive anchor identities')
    need(all(row[x+'_anchor_residual']!='0' for row in controls[1:] for x in ('U','V','Z')),
         'unchanged cousin anchor identities fail')
    out = dict(affine='(9x-247)/16', input_cycle=U, output_cycle=Z,
               normalized_coefficient=str(F(9,16)*P0),
               finite_repair=repaired, negative_pole=str(center),
               pole_values=[str(a) for a in values], pole_cycle_start=start,
               padding=padding, pole_minimum_multiplier=str(pmin),
               failed_guard_fixtures=bad, controls=controls)
    (HERE/'phase_change.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(repaired_depths=[x['output_full_depth'] for x in repaired],
                          controls=controls)),flush=True)


if __name__ == '__main__':
    main()
