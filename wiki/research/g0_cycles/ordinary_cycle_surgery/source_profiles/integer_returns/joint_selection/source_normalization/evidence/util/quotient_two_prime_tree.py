"""Minimum 2,3-free part of every difference, using two exact residue trees."""
from __future__ import annotations
import json
import math
import sys
from fractions import Fraction
from quotient_graph_probe import HERE, OUTPUT, source, normalized, require

sys.set_int_max_str_digits(0)


def core(n):
    n = abs(n)
    if not n:
        return 0
    n //= n & -n
    while n % 3 == 0:
        n //= 3
    return n


def colored_dyadic(values, ordered, colors):
    stack = [ordered]
    best = None
    nodes = candidates = 0
    while stack:
        ids = stack.pop()
        if len(ids) < 2 or len({colors[i] for i in ids}) < 2:
            continue
        x = values[ids[0]]
        mask = 0
        for i in ids[1:]:
            mask |= values[i] - x
        shift = (mask & -mask).bit_length() - 1
        children = [[], []]
        last = {}
        for i in ids:
            parity = (values[i] >> shift) & 1
            color = colors[i]
            children[parity].append(i)
            for other in range(3):
                j = last.get((1-parity, other))
                if other != color and j is not None:
                    q = (values[i] - values[j]) >> shift
                    require(q > 0 and q % 2 == 1, 'cross split odd difference')
                    candidates += 1
                    if best is None or q < best[0]:
                        best = (q, j, i, shift)
            last[parity, color] = i
        nodes += 1
        stack.extend(children)
    return best, nodes, candidates


def minimum_core(values):
    ordered = sorted(range(len(values)), key=values.__getitem__)
    unique = []
    zeros = []
    for i in ordered:
        if unique and values[i] == values[unique[-1]]:
            zeros.append((unique[-1], i))
        else:
            unique.append(i)
    stack = [unique]
    best = None
    ternary_nodes = dyadic_nodes = candidates = 0
    while stack:
        ids = stack.pop()
        if len(ids) < 2:
            continue
        x = values[ids[0]]
        g = 0
        for i in ids[1:]:
            g = math.gcd(g, values[i]-x)
            if g % 3:
                break
        v = 0
        while g % 3 == 0:
            g //= 3
            v += 1
        scale = 3**v
        colors = {i:((values[i]-x)//scale)%3 for i in ids}
        found, nodes, tests = colored_dyadic(values, ids, colors)
        require(found is not None, 'some two ternary colors')
        q, i, j, shift = found
        require(q % scale == 0 and (q//scale)%3 != 0, 'exact ternary division')
        d = q // scale
        if best is None or d < best[0]:
            best = (d, i, j, shift, v)
        ternary_nodes += 1
        dyadic_nodes += nodes
        candidates += tests
        for color in range(3):
            child = [i for i in ids if colors[i] == color]
            if len(child) > 1:
                stack.append(child)
    return best, zeros, (ternary_nodes, dyadic_nodes, candidates)


def main():
    w = json.loads((HERE/'quotient_graph_witness.json').read_text())['word']
    c,xs,D = source(w)
    cuts,ts,us = normalized(w,c,xs)
    found,zeros,counts = minimum_core(us)
    brute = min(core(v-u) for i,u in enumerate(us) for v in us[i+1:] if u!=v)
    require(found[0]==brute, 'small full-pair calibration')
    w = json.loads((HERE/'quotient_large_control_word.json').read_text())['word']
    c,xs,D = source(w)
    cuts,ts,us = normalized(w,c,xs)
    found,zeros,counts = minimum_core(us)
    d,i,j,a,b = found
    require(abs(us[i]-us[j])==d*2**a*3**b, 'full paid source difference')
    out=dict(K=len(w),A=sum(w),cuts=len(us),complete_pairs=len(us)*(len(us)-1)//2,
             zero_pairs=zeros,counts=counts,i=i,j=j,phases=[cuts[i],cuts[j]],
             preceding_twos=[ts[i-1],ts[j-1]],v2=a,v3=b,
             minimum_core_ratio=str(Fraction(d,c)))
    (OUTPUT / "quotient_two_prime_tree_result.json").write_text(json.dumps(out,indent=2)+'\n')
    print({k:v for k,v in out.items() if k!='minimum_core_ratio'})
    print('min core/c',float(Fraction(d,c)))


if __name__=='__main__':main()
