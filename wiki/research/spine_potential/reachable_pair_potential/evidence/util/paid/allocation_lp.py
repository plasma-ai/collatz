"""Construct exact rational original-source payment rows, without solving an LP."""
import sys, json, os
sys.set_int_max_str_digits(100000)
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
from .coupled_test import source_terms
from util.clipped_records import forest

def build(N):
    edges = forest(N)
    active = {z for z in range(3, N + 1) if z % 3 == 2}
    incoming = {z: {} for z in active}
    variables = []
    position = {}
    for y in range(1, N + 1):
        r = y
        h2 = F(1)
        prev = None
        while edges[r] and edges[r][0] <= N:
            z, o, m, b = edges[r]
            h2 *= F(3 ** (2 * o), 1 << 2 * m)
            if z in active:
                idx = len(variables)
                variables.append((y, z, prev))
                position[y, z] = idx
                incoming[z][y] = (h2, prev, idx)
                prev = idx
            r = z
    rows = []
    records = []
    for z in sorted(active):
        coeff = defaultdict(F)
        constant = F(0)
        g6 = F(2 * z - 1, 2 * z) ** 6
        for y, (h2, prev, idx) in incoming[z].items():
            coeff[idx] -= h2
            if prev is None:
                constant += g6 * h2
            else:
                coeff[prev] += g6 * h2
        terms, donors, visited = source_terms(z, 64 * z)
        constant -= terms[()]
        for y, zz, o, m, b, peak, rec, h2 in donors:
            prior = [r for r in rec if r in active]
            if prior:
                idx = position[y, prior[-1]]
                coeff[idx] -= h2
            else:
                constant -= h2
        rows.append((dict(coeff), constant, z))
        records.append((z, incoming[z]))
    return (variables, rows, records)
