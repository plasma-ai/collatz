"""Intersect a finite primitive catalogue with the infinite AB inverse IFS.

Each AB cylinder is native in the endpoint's 3-adic coordinate.  Substituting
its inverse removes one or two ternary digits.  An unfinished final B only
asserts nonempty cylinder intersection; it is not an integer orbit.
"""
from pathlib import Path
import json
from branch_gadgets import primitives

def decode(residue, k):
    backwards = []
    while k:
        if residue % 3 == 2:
            residue = (2 * residue - 1) // 3
            k -= 1
            residue %= 3 ** k
            backwards.append('A')
        elif residue % 3 == 1:
            if k == 1:
                backwards.append('B?')
                k = 0
            elif residue % 9 == 4:
                residue = (8 * residue - 5) // 9
                k -= 2
                residue %= 3 ** k
                backwards.append('B')
            else:
                return None
        else:
            return None
    return list(reversed(backwards))
