"""Finite prefix of the sparse formal H2 tape; no ordinary infinite realization is asserted."""

import math
from .arithmetic import Tape, require

def run():
    tape = Tape()
    tape.block((1, 1, 0) * 512)
    while tape.t < 2 ** 12:
        tape.filler()
    resets, macros = ([], [])
    for j in range(12, 17):
        start = tape.t
        tape.append(1 - tape.endpoint % 2)
        tape.block([int(e) for e in bin(j - 10)[3:]] + [0])
        anchor = tape.t
        tape.block((1, 1, 0) * (2 * j))
        resets.append(dict(j=j, start=start, anchor=anchor, end=tape.t, residue_bits=tape.residue.bit_length()))
        require(tape.residue >> start & 1, 'tape.residue >> start & 1')
        while tape.t < 2 ** (j + 1):
            t0 = tape.t
            tape.block([1] * j)
            E = 0
            while tape.pnum > (tape.t + 1) ** 4 << tape.t:
                tape.append(0)
                E += 1
            require(E >= 1, 'E >= 1')
            macros.append((t0, j, E))
    word = tape.word
    depth = [0] * (len(word) + 1)
    envelope = [0] * (len(word) + 1)
    for t in range(len(word) - 1, -1, -1):
        depth[t] = depth[t + 1] + 1 if word[t] else 0
        envelope[t] = max(3 * depth[t], envelope[t + 1] - 2)
    A = 1
    min_power, max_power = (100.0, 0.0)
    for t, e in enumerate(word):
        require(4 * A >= 1 << (t + depth[t]), 'finite forward-minimum multiplier condition')
        if t >= 2 ** 12:
            require(A * 16 >= (t + 1) ** 3 << t, 'A * 16 >= (t + 1) ** 3 << t')
            require(A <= 16 * (t + 1) ** 6 << t, 'A <= 16 * (t + 1) ** 6 << t')
            power = (math.log2(A) - t) / math.log2(t + 1)
            min_power = min(min_power, power)
            max_power = max(max_power, power)
        A *= 3 ** e
    summaries = []
    for j in range(12, 16):
        lo, hi = (2 ** j, 2 ** (j + 1))
        shallow = sum((envelope[t] <= 6 for t in range(lo, hi)))
        summaries.append(dict(stage=j, interval=[lo, hi], shallow=shallow, length=hi - lo, fraction=shallow / (hi - lo)))
    for r in resets[:-1]:
        require(envelope[r['anchor']] <= 6, "envelope[r['anchor']] <= 6")
    result = dict(length=len(word), resets=resets, intervals=summaries, multiplier_exponents=[min_power, max_power], even_counts=[min((E for _, _, E in macros)), max((E for _, _, E in macros))], warning='formal, source has forced unbounded one bits; no ordinary counterexample')
    return result
