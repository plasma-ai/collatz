"""First intersections of exact finite surplus covers; no height inference."""
from support import require
from pathlib import Path
import importlib.util
import json
import sys
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('cover', HERE / 'surplus_cover.py')
cover = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cover)

def carry(word):
    return cover.prefix_data(word)[-1][2]

def analyze(pattern, S):
    word = ''.join((cover.BLOCKS[int(b)] for b in pattern))
    remaining = set(range(3 ** S))
    rows = []
    for j, O, C in cover.prefix_data(word):
        modulus = 3 ** (O + S)
        inv = pow(2, -j, modulus)
        removed = []
        grouped = {}
        nodes = 0
        for a in sorted(remaining):
            z = (3 ** O * a + C) * inv % modulus
            hit, visited = cover.gain(z, O, j, S)
            nodes += visited
            if hit is None:
                continue
            P, M, u = hit
            Cu = carry(u)
            require('(2 ** M * (3 ** O * a + C) - 2 ** j * Cu) % 3 ** P == 0', (2 ** M * (3 ** O * a + C) - 2 ** j * Cu) % 3 ** P == 0)
            require('3 ** P * 2 ** j > 3 ** O * 2 ** M', 3 ** P * 2 ** j > 3 ** O * 2 ** M)
            if j:
                require('u and u[-1] != word[j - 1]', u and u[-1] != word[j - 1])
                require("word[j - 1] == '1'", word[j - 1] == '1')
                require("u.endswith('00')", u.endswith('00'))
            removed.append(a)
            key = (P, M, u)
            if key not in grouped:
                s = P - O
                require('s > 0', s > 0)
                residue = a % 3 ** s
                binary = pow(3 ** O, -1, 2 ** j) * -C % 2 ** j if j else 0
                n = binary + 2 ** j * ((residue - binary) * pow(2 ** j, -1, 3 ** s) % 3 ** s)
                if n == 0:
                    n = 2 ** j * 3 ** s
                x = n
                for b in word[:j]:
                    require('x % 2 == int(b)', x % 2 == int(b))
                    x = (3 * x + 1) // 2 if x % 2 else x // 2
                m = (2 ** M * x - Cu) // 3 ** P
                require('m > 0 and 2 ** M * x - Cu == 3 ** P * m', m > 0 and 2 ** M * x - Cu == 3 ** P * m)
                y = m
                for b in u:
                    require('y % 2 == int(b)', y % 2 == int(b))
                    y = (3 * y + 1) // 2 if y % 2 else y // 2
                require('y == x', y == x)
                grouped[key] = {'P': P, 'M': M, 'head': u, 'surplus': s, 'residue': residue, 'ternary_modulus': 3 ** s, 'least_positive_CRT_source': n, 'donor': m, 'endpoint': x, 'new_residues': 0}
            grouped[key]['new_residues'] += 1
        remaining.difference_update(removed)
        row = {'j': j, 'O': O, 'new': len(removed), 'left': len(remaining), 'nodes': nodes, 'heads': list(grouped.values())}
        rows.append(row)
    return {'pattern': pattern, 'S': S, 'modulus': 3 ** S, 'rows': rows, 'uncovered': sorted(remaining)}
