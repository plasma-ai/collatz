"""Exact ordinary integer in a long expanding 110/101 language cylinder.

This constructs one finite source, not an infinite orbit or a limit source.
The two roots above each residue are computed directly in the ceiling
recurrence 8*g_next=9*g+epsilon, epsilon in {0,1}.
"""

from __future__ import annotations

import argparse
import json
from support import output_path

from reserve_replay import lit
from pc_coupled import v


def construct(depth=18, no_three_equal=False):
    states = [(0, 0, -1, 0)]
    power8 = power9 = 1
    for _ in range(depth):
        new = []
        for root, last, old, run_length in states:
            for residue in (0, 7):
                if no_three_equal and residue == old and run_length == 2:
                    continue
                digit = (residue - last) % 8
                lifted = last + power9 * digit
                eps = int(residue == 7)
                lit.need((9 * lifted + eps) % 8 == 0, 'exact allowed digit')
                new.append(
                    (
                        root + power8 * digit,
                        (9 * lifted + eps) // 8,
                        residue,
                        run_length + 1 if residue == old else 1,
                    )
                )
        states = new
        power8 *= 8
        power9 *= 9
    g, last = min((r, z) for r, z, _, _ in states if r >= 3)
    n = 2 * g - 5
    hs, D = lit.complete_history(n)
    lit.need(len(hs) > 3 * depth, 'the native word exists')
    word = ''.join(str(hs[j]['x'] % 2) for j in range(3 * depth))
    blocks = [word[3 * j : 3 * j + 3] for j in range(depth)]
    lit.need(all(b in ('110', '101') for b in blocks), 'actual native language')
    for j in range(depth):
        x = hs[3 * j]['x']
        y = hs[3 * j + 3]['x']
        lit.need(
            8 * y == 9 * x + (5 if blocks[j] == '110' else 7), 'actual complete return'
        )
        lit.need(y > x, 'every complete macro expands')
    lit.need(
        hs[3 * depth]['x'] == 2 * last - 5, 'original and lifted macro endpoint agree'
    )
    shift = min(range(3 * depth + 1), key=lambda t: hs[t]['x'])
    original_n = n
    if shift:
        n = hs[shift]['x']
        hs, D = lit.complete_history(n)
    language_end = 3 * depth - shift
    end = next(z['t'] for z in hs if z['x'] < n)
    entry = n.bit_length()
    anchors = [
        t
        for t in range(entry, min(language_end, end) + 1)
        if D[t] == 3 * v(hs[t]['x'] + 1, 2)
    ]
    return dict(
        depth=depth,
        no_three_equal=no_three_equal,
        number_of_residue_classes=len(states),
        g=g,
        original_n=original_n,
        source_shift=shift,
        n=n,
        entry=entry,
        language_end=language_end,
        floor_exit=end,
        blocks=blocks,
        anchors=anchors,
        states=[
            dict(
                t=t, X=hs[t]['x'], s=hs[t]['s'], d=v(hs[t]['x'] + 1, 2), full_depth=D[t]
            )
            for t in anchors
        ],
        source_minimum_through_language=min(z['x'] for z in hs[: language_end + 1]),
    )


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--depth', type=int, default=18)
    parser.add_argument('--no-three-equal', action='store_true')
    args = parser.parse_args()
    lit.need(args.depth >= 1, 'positive finite depth')
    z = construct(args.depth, args.no_three_equal)
    suffix = ('restricted' if args.no_three_equal else '') + (
        str(args.depth) if args.depth != 18 else ''
    )
    target = (
        output_path('native_language_' + suffix + '.json')
        if suffix
        else output_path('native_language.json')
    )
    target.write_text(json.dumps(z, indent=2) + '\n')
    print(json.dumps(z))
