"""Finite residue moments, digit operations and failed GE companions."""

from fractions import Fraction as F
from itertools import product
from math import comb

from .words import first_meeting, ge_run, history, positive_v, require


def residue_moments():
    rows = []
    for multiplier in (3, 5):
        for length in range(1, 7):
            modulus = multiplier**length
            counts = [0]*(length+1)
            units = [0]*(length+1)
            for residue in range(modulus):
                x = 10**8*modulus+residue
                stack = [(x, 0, 0)]
                while stack:
                    value, depth, k = stack.pop()
                    if depth == length:
                        counts[k] += 1
                        if residue % multiplier:
                            units[k] += 1
                        continue
                    stack.append((2*value, depth+1, k))
                    if (2*value-1) % multiplier == 0:
                        ancestor = (2*value-1)//multiplier
                        require(ancestor > 0 and ancestor % 2 == 1, 'ordinary odd inverse')
                        stack.append((ancestor, depth+1, k+1))
            expected = [comb(length, k)*multiplier**(length-k) for k in range(length+1)]
            require(counts == expected, 'complete residue period word counts')
            require(units[1:] == counts[1:] and units[0] == (multiplier-1)*multiplier**(length-1),
                    'conditioning on endpoint units')
            moment = sum(F(counts[k], modulus)*F(multiplier**k, 2**length)**2
                         for k in range(length+1))
            require(moment == F(1+multiplier, 4)**length, 'exact second-moment identity')
            rows.append(dict(multiplier=multiplier, length=length,
                             counts=counts, unit_counts=units, moment2=str(moment)))
    return rows


def digit_tests():
    rows = []
    for count in (2, 4, 8, 12):
        survived = [0, 0, 0, 0]
        for tape in product((0, 1), repeat=count):
            v = positive_v(tape)
            require(ge_run(v, count)[0] == tape, 'least positive digit realizer')
            candidates = (v//243, (v+242)//243, 128*v, v+128**count)
            for j, w in enumerate(candidates):
                if w > 0 and len(ge_run(w, count+1)[0]) == count+1:
                    survived[j] += 1
        rows.append(dict(blocks=count, originals=2**count, survived=survived))
    require([r['survived'] for r in rows] == [[0, 0, 0, 0], [0, 0, 0, 0],
                                                        [0, 0, 0, 6], [0, 0, 0, 56]],
            'declared digit-operation domains')
    require(positive_v((0, 0)) == 2706 and ge_run(2706+128**2, 3)[0] == (0, 0),
            'literal failed extension witness')
    return rows


def failed_ge_companions(fixtures):
    f = fixtures[2]
    v, n = int(f['v']), int(f['n'])
    rows = []
    for a, b, shift, survives, h, d in ((1, 576, -535, 1, -278, -449),
                                      (27, 8192, -7597, 0, -283, -456)):
        numerator = a*v+shift
        require(numerator % b == 0, 'integral candidate GE head')
        w = numerator//b
        m = 36*w+31
        require(len(ge_run(w, f['K']+1)[0]) == survives, 'finite GE survival only')
        meeting = first_meeting(n, m)
        require((meeting['odd_excess'], meeting['time_excess']) == (h, d),
                'actual complete prices differ from proposed potential ratio')
        require(meeting['endpoint'] == 20 and meeting['original_steps'] == 1542,
                'meeting is after the retained GE segment')
        rows.append(dict(a=a, b=b, shift=shift, source=m,
                         GE_blocks=survives, actual_meeting=meeting))
    return rows


def controls():
    signed = []
    for n in (1, 5, 17):
        rows, end, positions = history(n, 3, -1)
        require(end[0] == n and positions[n] == 0, 'native positive signed cycle')
        signed.append(dict(source=n, period=len(rows), price=str(end[1])))
    require((5*5+1)//2 == 13, 'native five ordinary predecessor')
    return dict(signed_cycles=signed, native_five_price='5/2')
