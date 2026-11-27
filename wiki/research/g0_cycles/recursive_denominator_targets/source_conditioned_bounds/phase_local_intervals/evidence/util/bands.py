"""Finite source-paid orbit bands with the original primitive excess charge."""

import math
import sys
from fractions import Fraction

from phases import phases, require
from audit import strip23

sys.set_int_max_str_digits(0)


def band(seed, c, source_excess, multiplier=3, offset=None, steps=256):
    """The actual unit conclusion requires c=1 and global source minimality.

    At native c>1 this returns only a scaled band certificate. Every orbit row
    is nevertheless an actual integer row at the SAME native forcing c.
    """
    if seed <= c or c <= 0:
        return None
    actual_offset = c if offset is None else offset
    values, word, excess = [seed], [], 0
    y = seed
    for h in range(1, steps+1):
        z = multiplier*y + actual_offset
        if z <= 0:
            return None
        e = (z & -z).bit_length()-1
        require(e >= 1, "nonodd band state")
        y = z >> e
        word.append(e)
        excess += e-1
        values.append(y)
        if y <= c or excess >= source_excess:
            return None
        upper = (max(values)+c-1)//c
        capacity = (upper-1)//2
        if len(values) > capacity:
            require(min(values) > c and max(values) <= upper*c,
                    "false band endpoints")
            return {"seed": seed, "word": word, "values": values,
                    "B": upper, "odd_slots_at_unit": capacity,
                    "number_of_states": len(values), "E": excess,
                    "source_E": source_excess,
                    "min_over_c": str(Fraction(min(values),c)),
                    "max_over_c": str(Fraction(max(values),c))}
    return None


def small_source(w):
    d,ns = phases(w)
    g = math.gcd(d,ns[0]); c = d//g
    seeds = sorted({strip23(ns[j]-ns[i]) for i in range(len(w))
                    for j in range(i+1,len(w))})
    trials = 0
    for u in seeds:
        if u <= d:
            continue
        require(u % g == 0, "lost full G in a pair seed")
        trials += 1
        hit = band(u//g,c,sum(w)-len(w))
        if hit:
            return {"seed_U":u,"trials":trials,"band":hit}
    return {"trials":trials,"band":None}
