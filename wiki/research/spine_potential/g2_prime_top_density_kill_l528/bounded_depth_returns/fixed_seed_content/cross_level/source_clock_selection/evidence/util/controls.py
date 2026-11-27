"""Exact finite checks for controls; no infinite exclusion is asserted."""
from common import ROOT, BASE, TMP, need
from pathlib import Path
from itertools import product
import json
from fractions import Fraction as F
import sys
from arithmetic import macro_floors, pairs, form, record, lift
from delayed_image import coefficients

def main():
    floors = macro_floors(12)
    for k in range(1, 13):
        residues = []
        for bits in product((136, 172), repeat=k):
            a, E = (1, 0)
            for j, c in enumerate(bits):
                a, E = (243 * a, 243 * E + c * 128 ** j)
            residues.append(-E * pow(a, -1, 128 ** k) % 128 ** k)
        need(min(residues) == floors[k - 1]['z'], "min(residues) == floors[k - 1]['z']")
        need(len(set(residues)) == 2 ** k, 'len(set(residues)) == 2 ** k')
    wrong_digit = (40 - 77) * pow(243 ** 2, -1, 128) % 128
    wrong_R = 40 + 128 * wrong_digit
    bad_next = pairs(wrong_R, 7)[7][2] % 128
    need((wrong_R, bad_next) == (12712, 70), '(wrong_R, bad_next) == (12712, 70)')
    need(bad_next not in (40, 92), 'bad_next not in (40, 92)')
    conductor = []
    for n in (1, 2, 3, 4):
        _, D, J = coefficients(6, n)
        conductor.append(dict(n=n, D=D, J=J))
    need(conductor[1]['D'] == conductor[2]['D'] == 11, "conductor[1]['D'] == conductor[2]['D'] == 11")
    c = [0, 1392, -1624, 240, 7]
    P = pairs(38, 6)
    Fs = [form(c, P, i) for i in range(3)]
    need(all((a * 38 + b == 0 and a % 2 for a, b in Fs[:2])), 'all((a * 38 + b == 0 and a % 2 for a, b in Fs[:2]))')
    circuit = record(38, *Fs[2])
    need(circuit['primitive'] == [57, -118] and circuit['Q'] == F(2048, 175), "circuit['primitive'] == [57, -118] and circuit['Q'] == F(2048, 175)")
    circuit.update(z=38, c=c, forms=Fs, price=sum(map(abs, c)))
    count = equal = 0
    for t in range(1, 13):
        for ww in product('EC', repeat=t):
            a, E = (1, 0)
            for j, ch in enumerate(ww):
                if ch == 'E':
                    a, E = (3 * a, 3 * E)
                else:
                    E += 2 ** j
            R = -E * pow(a, -1, 2 ** t) % 2 ** t
            endpoint = (a * R + E) // 2 ** t
            need(endpoint <= a, 'endpoint <= a')
            count += 1
            equal += endpoint == a
    z = 1026
    f = (1, -2)
    residue_counter = dict(z=z, M=10, R=2, target=f, record=record(z, *f), lift=lift(z, 0, *f))
    need(residue_counter['record']['Q'] == F(1024, 3) > 2, "residue_counter['record']['Q'] == F(1024, 3) > 2")
    need(residue_counter['lift']['c'] == [12308, -1536, -2565], "residue_counter['lift']['c'] == [12308, -1536, -2565]")
    equality_P = pairs(2, 3)
    equality_c = [5, -3, 1]
    need(form(equality_c, equality_P, 0) == (-1, 2), 'form(equality_c, equality_P, 0) == (-1, 2)')
    need(form(equality_c, equality_P, 1) == (15, 0), 'form(equality_c, equality_P, 1) == (15, 0)')
    need(record(2, *form(equality_c, equality_P, 1))['Q'] == 2, "record(2, *form(equality_c, equality_P, 1))['Q'] == 2")
    for j in range(1, 21):
        R = 2 ** (3 * j) - 4
        need(pairs(R, 3 * j)[-1][2] == 3 ** (2 * j) - 4, 'pairs(R, 3 * j)[-1][2] == 3 ** (2 * j) - 4')
        a, E, _ = pairs(R, 3 * j)[-1]
        need((a, E) == (9 ** j, 4 * (9 ** j - 8 ** j)), '(a, E) == (9 ** j, 4 * (9 ** j - 8 ** j))')
    rational = F(-172, 115)
    state = rational
    word = ''
    for _ in range(7):
        even = state.numerator % 2 == 0
        word += '1' if even else '0'
        state = 3 * state / 2 if even else (state + 1) / 2
    need(word == '1101110' and state == rational, "word == '1101110' and state == rational")
    report = dict(independent_floor_depth=12, wrong_extension=dict(R=wrong_R, actual_next_residue=bad_next), exit6=conductor, source38=circuit, minimal_endpoint_test=dict(words=count, equality_cases=equal), residue_counter=residue_counter, attained_ceiling=dict(z=2, c=equality_c, root=[-1, 2], raw=[15, 0], content=15, Q=2))
    (TMP / 'controls.json').write_text(json.dumps(report, indent=2, default=str) + '\n')
    print('PASS: independent enumeration, exact row counterexamples,', count, 'minimal-endpoint cases, and formal rational control')
