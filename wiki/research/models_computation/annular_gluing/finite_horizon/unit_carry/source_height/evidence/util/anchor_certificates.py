"""Complete original-source partitions for two fixed critical anchors.

All integers and cells are regenerated. A visit limit is a failure, never
accepted evidence. Finite rank checks and the gain ceilings are recomputed.
"""

from util.anchored_forward import search
from util.shell_checks import gain_cylinders
from util.deep_sources import require


def run_checks():
    gain_cylinders()
    expected = [
        (
            32428961494589,
            22,
            16713495,
            252,
            264259,
            111369,
            2,
            dict(first_letter=3408166, guard=3296798, rank=111369, depth=0, core=0),
        ),
        (
            102328708446629,
            42,
            706002226,
            304,
            25674322,
            12005213,
            85,
            dict(
                first_letter=175730349, guard=163725136, rank=12005213, depth=0, core=0
            ),
        ),
    ]
    rows = []
    for z, G, M, D, visits, singles, full, counts in expected:
        row = search(z, G)
        require(row['complete'], 'entire original-source partition exhausted')
        require(not row['exact_anchor_hits'], 'declared anchor census has no hit')
        require(
            (row['source_cap'], row['depth_cap']) == (M, D),
            'exact source and depth caps',
        )
        require(row['counts'] == counts, 'exact partition by certificate type')
        require(
            (row['visits'], row['singleton_rank_checks'], row['singleton_full_windows'])
            == (visits, singles, full),
            'complete traversal and singleton census',
        )
        require(
            row['singleton_rank_drops'] == singles,
            'every singleton closes by its own rank',
        )
        rows.append(row)
    return dict(anchors=rows)
