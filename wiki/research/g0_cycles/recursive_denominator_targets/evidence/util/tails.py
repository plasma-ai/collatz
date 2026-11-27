"""Complete-gcd signed-tail dynamic program; a conditional constructor."""
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path
from .core import V, prim, rank, comps, decode, ASSETS, require
HERE = ASSETS
def construct(word, allow_no_pulse=False):
    root, repeat = prim(word)
    rots = [root[i:] + root[:i] for i in range(len(root))]
    w = min(rots, key=lambda z: V(z)[0])
    nw, d = V(w)
    if not (d > 0 and sum(w) < 2 * len(w) and all((c in (1, 2) for c in w))):
        raise AssertionError('exact obligation failed')
    g = math.gcd(nw, d)
    k = len(w)
    a = 0
    weights = []
    for i, c in enumerate(w):
        weights.append(3 ** (k - 1 - i) * 2 ** a)
        a += c
    if not sum(weights) == nw:
        raise AssertionError('exact obligation failed')
    attempts = []
    choices_q = list(range(1, k - 2)) + ([None] if allow_no_pulse else [])
    for q in choices_q:
        if q is not None and w[q] < 2:
            continue
        first = 1 if q is None else q + 2
        positive = 0 if q is None else 2 * weights[q]
        states = {(0, 0, q is not None and w[q - 1] == 2): (0, 0)}
        for i in range(first, k):
            new = {}
            for (prev, res, nonbinary), (weight, mask) in states.items():
                for bit in (0, 1):
                    ft = w[i - 1] + prev - bit
                    if ft < 1:
                        continue
                    key = (bit, (res + bit * weights[i]) % g, nonbinary or ft >= 3)
                    value = (weight + bit * weights[i], mask | bit << i)
                    if key not in new or value[0] > new[key][0]:
                        new[key] = value
            states = new
        choices = []
        for (last, res, nonbinary), (weight, mask) in states.items():
            if res != positive % g or weight <= positive:
                continue
            if not (nonbinary or w[-1] + last >= 3):
                continue
            h = [1] * k
            if q is not None:
                h[q] = 2
            for i in range(first, k):
                h[i] = 1 - (mask >> i & 1)
            t = tuple((w[i] + h[(i + 1) % k] - h[i] for i in range(k)))
            if not (min(t) >= 1 and max(t) >= 3 and (len(t) == k) and (sum(t) == sum(w))):
                raise AssertionError('exact obligation failed')
            nt, dt = V(t)
            charge = positive - weight
            if not (dt == d and 2 * (nt - nw) == charge < 0 and (charge % g == 0)):
                raise AssertionError('exact obligation failed')
            if not (math.gcd(nt, d) % g == 0 and rank(t) < rank(w)):
                raise AssertionError('exact obligation failed')
            if math.gcd(nt, d) == g:
                ww = w * repeat
                tt = t * repeat
                nww, dd = V(ww)
                ntt, _ = V(tt)
                if not (math.gcd(nww, dd) == math.gcd(ntt, dd) and rank(tt) < rank(ww)):
                    raise AssertionError('exact obligation failed')
                return dict(source=ww, target=tt, root_source=w, root_target=t, repeat=repeat, K=len(ww), A=sum(ww), D=dd, g=math.gcd(nww, dd), source_N=nww, target_N=ntt, source_rank=rank(ww), target_rank=rank(tt), pulse=q, profile=h, positive_weight=positive, negative_weight=weight, signed_charge=charge, source_start=str(F(nww, dd)), target_start=str(F(ntt, dd)), attempts=attempts)
            choices.append(dict(weight=weight, g_target=math.gcd(nt, d)))
        attempts.append(dict(pulse=q, states=len(states), maximal_admitted=choices))
    return dict(source=word, admitted=False, attempts=attempts)
