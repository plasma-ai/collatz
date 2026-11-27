"""Cross-check finite orbit coverage against compositions and the cone refutation."""

from storage import output_path
from math import gcd
from pathlib import Path
import json
from hard_fibers import carry, minimum_source, necklaces, targets
from block_charge import baseline, verify_target
from bounded_drop import search


def compositions(n, A):
    if n == 1:
        yield (A,)
        return
    for a in range(1, A - n + 2):
        for tail in compositions(n - 1, A - a):
            yield ((a,) + tail)


def main():
    p = output_path('')
    comparisons = 0
    for n in range(2, 9):
        by_clock = {}
        for w in necklaces(n):
            A = sum(w)
            if 2**A <= 3**n:
                continue
            s = minimum_source(w)
            if A not in by_clock:
                by_clock[A] = [(v, carry(v)) for v in compositions(n, A)]
            expected = set()
            for v, c in by_clock[A]:
                if c >= s['C'] or c % s['G']:
                    continue
                cs = [carry(v[i:] + v[:i]) for i in range(n)]
                expected.add(min(cs) // s['G'])
            actual = {t['Y'] for t in targets(n, A, s['d'], s['Y'])}
            if not actual == expected:
                raise RuntimeError((s, actual, expected))
            comparisons += 1
    hard = json.loads((p / 'hard_fibers_28_1000000_1000.json').read_text())
    if not [
        (s['G'], s['Y'], s['d'], len(s['targets'])) for s in hard['candidates']
    ] == [
        (200063, 151685, 33587, 77),
        (91595, 27095, 7493, 25),
        (32435, 385043, 24917, 220),
    ]:
        raise RuntimeError(
            "Failed obligation: [(s['G'], s['Y'], s['d'], len(s['targets'])) for s in hard['candidates']] == [(200063, 151685, 33587, 77), (91595, 27095, 7493, 25), (32435, 385043, 24917, 220)]"
        )
    if not not hard['counterexamples']:
        raise RuntimeError("Failed obligation: not hard['counterexamples']")
    small = json.loads((p / 'small_denominators_1000_40.json').read_text())
    if not (small['starts'] == 2959554 and len(small['sources']) == 10):
        raise RuntimeError(
            "Failed obligation: small['starts'] == 2959554 and len(small['sources']) == 10"
        )
    if not small['max_length'] < small['step_limit']:
        raise RuntimeError(
            "Failed obligation: small['max_length'] < small['step_limit']"
        )
    if not (not small['unresolved'] and (not small['counterexamples'])):
        raise RuntimeError(
            "Failed obligation: not small['unresolved'] and (not small['counterexamples'])"
        )
    block = json.loads((p / 'block_charge.json').read_text())
    if not (
        block['small_count'],
        block['single_successes'],
        block['joint_successes'],
    ) == (2205, 2123, 2202):
        raise RuntimeError(
            "Failed obligation: (block['small_count'], block['single_successes'], block['joint_successes']) == (2205, 2123, 2202)"
        )
    if not len(block['joint_failures']) == 3:
        raise RuntimeError("Failed obligation: len(block['joint_failures']) == 3")
    if not [s['source']['G'] for s in block['joint_failures']] == [295, 209, 209]:
        raise RuntimeError(
            "Failed obligation: [s['source']['G'] for s in block['joint_failures']] == [295, 209, 209]"
        )
    s = next((s for s in hard['candidates'] if s['G'] == 91595))
    native_targets = targets(s['N'], s['A'], s['d'], s['Y'])
    if not (native_targets == s['targets'] and len(native_targets) == 25):
        raise RuntimeError(
            "Failed obligation: native_targets == s['targets'] and len(native_targets) == 25"
        )
    phase_words = set()
    for t in native_targets:
        word = tuple(t['word']) * t['repeats']
        for i in range(len(word)):
            v = word[i:] + word[:i]
            if carry(v) < s['C']:
                phase_words.add(v)
    rows = []
    for k in (2, 3, 4):
        b = baseline(tuple(s['word']), k)
        hit, visits, dead = search(b, s['G'], s['A'] - s['N'])
        if not hit is None:
            raise RuntimeError('Failed obligation: hit is None')
        monotone = []
        for v in phase_words:
            sb = sv = 0
            holds = True
            for a, aa in zip(b, v):
                sb += a
                sv += aa
                if sv > sb:
                    holds = False
                    break
            if holds:
                monotone.append(v)
        if not not monotone:
            raise RuntimeError((k, monotone))
        rows.append(
            dict(
                k=k,
                baseline_C=carry(b),
                visits=visits,
                dead=dead,
                complete_native_phase_words=len(phase_words),
                monotone_targets=0,
            )
        )
    (p / 'monotone_complete.json').write_text(json.dumps(rows, indent=2) + '\n')
    signed = json.loads((p / 'signed_drop.json').read_text())
    if not (
        signed['target']['Y'] == 9403 and signed['target']['affine'] == [3432, -12409]
    ):
        raise RuntimeError(
            "Failed obligation: signed['target']['Y'] == 9403 and signed['target']['affine'] == [3432, -12409]"
        )
    verify_target(s, tuple(signed['target']['word']))
    if not (min(signed['losses']) == -1 and max(signed['losses']) == 4):
        raise RuntimeError(
            "Failed obligation: min(signed['losses']) == -1 and max(signed['losses']) == 4"
        )
    print(
        'PASS',
        comparisons,
        'composition/native comparisons;',
        len(native_targets),
        'complete native targets;',
        len(phase_words),
        'phases; three empty monotone cones; signed repair.',
    )


if __name__ == '__main__':
    main()
