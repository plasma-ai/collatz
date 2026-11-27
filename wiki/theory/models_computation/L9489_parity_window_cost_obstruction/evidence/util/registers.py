"""Exact parity-carry interface; no claim of a paying rank."""
import json
from pathlib import Path
import sys
from .support import module, require
controls = module('automata')
union_control, run = (controls.union_control, controls.run)
oddpart = controls.oddpart

def native(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2

def registers(n):
    a, c = (1, 0)
    word = []
    for i in range(n.bit_length()):
        b = n >> i & 1
        p = c + a * b & 1
        c = (3 ** p * (c + a * b) + p) // 2
        a *= 3 ** p
        word.append(p)
    return (word, a, c)

def run_checks():
    ud, uf, _ = union_control()
    checked = 0
    append_counts = {1: 0, 2: 0}
    samples = list(range(3, 8192, 2)) + [51978239, 1332145439]
    for n in samples:
        p, a, c = registers(n)
        x = n
        for b in p:
            require(x > 1 and x & 1 == b, 'Failed obligation: x > 1 and x & 1 == b')
            x = native(x)
        require(c == x and a == 3 ** sum(p), 'Failed obligation: c == x and a == 3 ** sum(p)')
        m = oddpart(3 * n + 1)
        if uf[run(ud, n)] or uf[run(ud, m)]:
            continue
        v = (3 * n + 1 & -(3 * n + 1)).bit_length() - 1
        q, _, _ = registers(m)
        length = len(q) - (len(p) - v)
        require(length in (1, 2), 'Failed obligation: length in (1, 2)')
        tail, x = ([], c)
        for _ in range(length):
            tail.append(x & 1)
            x = native(x)
        require(q == p[v:] + tail, 'Failed obligation: q == p[v:] + tail')
        append_counts[length] += 1
        checked += 1
    witnesses = []
    for k in (1, 2, 3, 4):
        mask = (1 << k) - 1
        seen = {}
        witness = None
        for n in range(1, 8192):
            _, a, c = registers(n)
            key = (a & mask, c & mask)
            p = c & 1
            nxt = (a * 3 ** p & mask, (3 ** p * c + p) // 2 & mask)
            if key in seen and seen[key][3] != nxt:
                old = seen[key]
                witness = dict(k=k, inputs=[old[0], n], registers=[[old[1], old[2]], [a, c]], same_residues=list(key), next_bit=0, different_next_residues=[list(old[3]), list(nxt)])
                break
            seen[key] = (n, a, c, nxt)
        require(witness is not None, 'Failed obligation: witness is not None')
        witnesses.append(witness)
    result = dict(register_samples=len(samples), all_input_interface='proved in the retained register interface', checked_shift_pairs=checked, appended_bit_counts=append_counts, fixed_modulus_counterexamples=witnesses)
    return result
