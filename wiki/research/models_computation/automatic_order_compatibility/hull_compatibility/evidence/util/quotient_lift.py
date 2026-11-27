"""Same-integer counterexample to the repaired residue-quotient rank.

Every ternary-unit subsystem state is an endpoint of a canonical source word
with its residue quotient already zero. This script constructs exact prefixes
and replays their native words; the general argument is in L7745_canonical_affine_endpoints/_proof.md.
"""
import json
from pathlib import Path
from probe import aff, canonical, native_replay, replay, v2
HERE = Path(__file__).resolve().parent

def prefix_to(target, extra=0):
    if not (target > 0 and target % 3):
        raise AssertionError('target > 0 and target % 3')
    power, g_count = (1, 0)
    while power <= target:
        power *= 81
        g_count += 1
    power *= 81 ** extra
    g_count += extra
    top, word, exponents = (target, '', [])
    for _ in range(g_count):
        k = next((k for k in range(162) if (64 * pow(2, k, 243) * top - 65) % 243 == 81))
        previous = (64 * 2 ** k * top - 65) // 81
        if not (previous > 0 and previous % 3 == 1):
            raise AssertionError('previous > 0 and previous % 3 == 1')
        top, word = (previous, 'g' + 'h' * k + word)
        exponents.append(k)
    p, d, c = aff(word)
    if not (p == power and 0 < top < d):
        raise AssertionError('p == power and 0 < top < d')
    if not replay(top, word)[-1] == target:
        raise AssertionError('replay(top, word)[-1] == target')
    if not native_replay(4 * top, ''.join(('001111' if t == 'g' else '0' for t in word)))[-1] == 4 * target:
        raise AssertionError("native_replay(4 * top, ''.join(('001111' if t == 'g' else '0' for t in word)))[-1] == 4 * target")
    if not canonical(word)[:2] == (top, target):
        raise AssertionError('canonical(word)[:2] == (top, target)')
    return dict(source=str(top), target=target, word=word, backward_exponents=exponents, G=g_count, native_clock=6 * g_count + word.count('h'), P=str(p), D=str(d), C=str(c))

def rank0(a):

    def enabled(x):
        return x % 64 == 15
    if a % 2 == 0:
        s = v2(a)
        c = a >> s
        return (c if enabled(c) else 0, s)
    if not enabled(a):
        return (0, 0)
    r = v2(17 * a + 65) // 6
    b = (81 ** r * ((17 * a + 65) // 64 ** r) - 65) // 17
    s, c = (v2(b), b >> v2(b))
    if not enabled(c):
        return (0, r + s)
    return (c, r + s) if c < a else (0, 0)

def main():
    rows = [prefix_to(b) for b in (1, 2, 5, 15 + 64, 33884033962703, 42884480484047)]
    for row in rows:
        b, p = (row['target'], int(row['P']))
        if b % 64 == 15:
            nxt = (81 * b + 65) // 64
            row['first_g'] = nxt
            row['quotient_before'] = b // p
            row['quotient_after'] = nxt // (81 * p)
            row['rank_before'] = [b // p, *rank0(b)]
            row['rank_after'] = [nxt // (81 * p), *rank0(nxt)]
    bad = rows[4]
    if not bad['quotient_before'] == bad['quotient_after'] == 0:
        raise AssertionError("bad['quotient_before'] == bad['quotient_after'] == 0")
    if not bad['rank_before'] < bad['rank_after']:
        raise AssertionError("bad['rank_before'] < bad['rank_after']")
    b = bad['target']
    tail = replay(b, 'ggghgggh')
    if not (tail[-1] % 2 == 1 and tail[-1] % 64 != 15):
        raise AssertionError('tail[-1] % 2 == 1 and tail[-1] % 64 != 15')
    bad['exact_repair_clock'] = {'incoming_2B': 9, 'B': 8, 'gB': 7, 'exit': 0}
    for s in range(21):
        if not replay(2 ** s * b, 'h' * s + 'ggghgggh')[-1] == tail[-1]:
            raise AssertionError("replay(2 ** s * b, 'h' * s + 'ggghgggh')[-1] == tail[-1]")
    delays = []
    for extra in (1, 4, 16):
        row = prefix_to(b, extra)
        row['zero_tail_margin'] = row['native_clock'] - int(row['source']).bit_length()
        if not row['zero_tail_margin'] > bad['native_clock'] - int(bad['source']).bit_length():
            raise AssertionError("row['zero_tail_margin'] > bad['native_clock'] - int(bad['source']).bit_length()")
        delays.append(row)
    bad['longer_zero_tails'] = delays
    (HERE.parent / 'output/quotient_lift.json').write_text(json.dumps(rows, indent=2) + '\n')
    print(json.dumps(dict(target=bad['target'], source_bits=int(bad['source']).bit_length(), prefix_native_clock=bad['native_clock'], G=bad['G'], before=bad['rank_before'], after=bad['rank_after'], incoming_halving_checks=21), indent=2))
if __name__ == '__main__':
    main()
