"""Exact rational band-word counts and a finite-to-uniform block bound."""
from collections import defaultdict
from functools import lru_cache

# The working band is (9/16)*(14/5)*(1+10^-6).
HN, HD = 63 * 1000001, 40 * 1000000

@lru_cache(None)
def powers(p):
    j, i = p
    a, b = 2*j+i, 4*j+i
    return 3**max(a, 0) * 2**max(-b, 0), 3**max(-a, 0) * 2**max(b, 0)

@lru_cache(None)
def sign(p):
    a, b = powers(p)
    return (a > b) - (a < b)

@lru_cache(None)
def fits(p):
    a, b = powers(p)
    return a*HD <= b*HN

def sub(a, b):
    return a[0]-b[0], a[1]-b[1]

def counts(limit):
    # mass -> ((current-minimum),(maximum-minimum)) -> multiplicity.
    layers = defaultdict(lambda: defaultdict(int))
    layers[0][((0, 0), (0, 0))] = 1
    total = [0]*(limit+1)
    stops = [0]*(limit+1)
    maximum_states = 0
    for mass in range(limit+1):
        layer = layers.pop(mass, {})
        maximum_states = max(maximum_states, len(layer))
        for (cur, mx), count in layer.items():
            total[mass] += count
            for i in range(3):
                mass2 = mass+4+i
                if mass2 > limit:
                    continue
                nxt = cur[0]+1, cur[1]+i
                if sign(nxt) < 0:
                    top = sub(mx, nxt)
                    key = (0, 0), top
                elif sign(sub(nxt, mx)) > 0:
                    top = nxt
                    key = nxt, nxt
                else:
                    top = mx
                    key = nxt, mx
                if fits(top):
                    layers[mass2][key] += count
                    # This edge crosses precisely these stopping masses.
                    for cut in range(mass+1, mass2+1):
                        stops[cut] += count
    # Stops near limit need omitted terminal masses, so ignore final 5.
    return total, stops, maximum_states
