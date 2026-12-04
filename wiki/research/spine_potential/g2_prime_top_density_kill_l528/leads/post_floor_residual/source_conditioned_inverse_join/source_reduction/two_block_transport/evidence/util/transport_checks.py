"""Guarded rewrite tests, the greedy failure and an explicit high-complexity word."""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import json
from support import info, source, replay, require
HERE = Path(__file__).resolve().parents[1] / "assets"
trigger=json.loads((HERE/"head_witness.json").read_text())

def rewrite(d, h, c, C, v):
    L, P, D = info(v)
    if P > d + 2 or L > h + 3:
        return None
    hh = h + 3 - L
    num = 3 ** d * C + 8 * c - 2 ** hh * D
    if num % 3 ** P:
        return None
    return (d + 2 - P, hh, num // 3 ** P)

def run():
    require(rewrite(0, 2, 1, 5, '11') == (0, 3, -3), "rewrite(0, 2, 1, 5, '11') == (0, 3, -3)")
    require(rewrite(0, 2, 1, 7, '') == (2, 5, 15), "rewrite(0, 2, 1, 7, '') == (2, 5, 15)")
    checked = 0
    for C in (5, 7):
        for L in range(6):
            for bits in product('01', repeat=L):
                v = ''.join(bits)
                got = rewrite(0, 2, 1, C, v)
                if C == 7 and '1' in v:
                    require(got is None, 'got is None')
                checked += 1
    rows = []
    for s in (0, 3, 10, 11, 12, 25):
        pre = '110' * s + '101'
        word = pre + trigger['w']
        n = source(word)
        x = replay(n, pre)
        m = (x + 1) // 4
        require((x + 1) % 4 == 0 and m % 3 == 0, '(x + 1) % 4 == 0 and m % 3 == 0')
        z = replay(n, word)
        require(replay(m, '111' + trigger['head']) == z, "replay(m, '111' + trigger['head']) == z")
        theta = 4 * F(8, 9) ** (s + 1)
        rows.append(dict(initial_110_blocks=s, Theta=str(theta), strict=theta > 1, normalized_donor_multiple_of_three=True))
    tail = ''.join((''.join(('01' if b == '0' else '11' for b in ''.join(bs))) for m in range(1, 7) for bs in product('01', repeat=m)))
    bw = '0001' + tail
    trigger_bits = ''.join(('0' if trigger['w'][i:i + 3] == '110' else '1' for i in range(0, len(trigger['w']), 3)))
    require('00000' not in bw and trigger_bits not in bw, "'00000' not in bw and trigger_bits not in bw")
    for m in range(1, 7):
        for bs in product('01', repeat=m):
            encoded = ''.join(('01' if b == '0' else '11' for b in bs))
            require(encoded in bw, 'encoded in bw')
    w = ''.join(('110' if b == '0' else '101' for b in bw))
    o = 0
    for t, b in enumerate(w, 1):
        o += int(b)
        require(3 ** o >= 2 ** t, '3 ** o >= 2 ** t')
    report = dict(rewrite_word_checks=checked, priced_failure=rows, trigger_block_bits=trigger_bits, complexity_countermodel=dict(block_prefix='0001', tail_encoding=['01', '11'], tested_factor_lengths=[2, 4, 6, 8, 10, 12], distinct_encoded_factors=[2, 4, 8, 16, 32, 64]))
    return report
