"""Direct fixed-fixture replay of paid expanding-language repairs."""

import json
from fractions import Fraction as F
from support import output_path

from handoff_replay import run


N = 109777992601182043
OLD = (57, 57, 66, 57, 1)
FRESH = (70, 55, 74, 61, 7)
REPLACEMENT = (76, 53, 82, 62, 3)
CASES = [
    (
        1783422971,
        3,
        31,
        51,
        (49, 35, 52, 48, 1),
        (32, 31, 38, 32, 1),
        ((32, 31, 38, 32, 1), (37, 36, 41, 41, 1)),
        F(26413028416646822699956718825, 94945821311003902404248731648),
    ),
    (N, 3, 58, 60, FRESH, OLD, (OLD, FRESH), F(28681, 65377)),
    (
        N,
        3,
        58,
        70,
        REPLACEMENT,
        OLD,
        (OLD, FRESH),
        F(
            353338916728224644092242623510190822685084375,
            10309485170270368714462831241721980773236760576,
        ),
    ),
    (
        N,
        3,
        58,
        69,
        (66, 56, 70, 53, 1),
        OLD,
        (OLD, (59, 57, 63, 63, 4)),
        F(
            42712017745895463956259839140472088340507895,
            48277186264844938239712329683057601185579008,
        ),
    ),
    (
        N,
        3,
        60,
        70,
        REPLACEMENT,
        OLD,
        (FRESH, OLD),
        F(
            6162888082469034491311916231227635353773375,
            105181128050695748237862068284389941045764096,
        ),
    ),
]


if __name__ == '__main__':
    out = [run(spec) for spec in CASES]
    output_path('native_replay.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
    print(
        json.dumps(
            [
                {
                    k: z[k]
                    for k in (
                        'n',
                        't',
                        'u',
                        'paid_factor',
                        'potential_half_squared',
                        'peak_factor',
                        'acquisition_factor',
                    )
                }
                for z in out
            ],
            default=str,
        )
    )
