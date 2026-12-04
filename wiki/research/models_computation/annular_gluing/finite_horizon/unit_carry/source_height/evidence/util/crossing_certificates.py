"""Three complete conditional original-source partitions at first crossings."""

from util.anchored_forward import search
from util.deep_sources import require


def run_checks():
    expected = [
        (
            32428961494589,
            737,
            13062743,
            249,
            139337,
            61985,
            2,
            (2495478, 2433494, 61985),
        ),
        (
            28825743550745,
            745,
            16035070,
            252,
            222300,
            96541,
            2,
            (3238560, 3142019, 96541),
        ),
        (
            102328708446629,
            872,
            337060149,
            294,
            3251121,
            1219149,
            23,
            (83494830, 82275681, 1219149),
        ),
    ]
    rows = []
    for z, lam, M, D, visits, singles, full, counts in expected:
        r = search(z, 12, first_crossing=True)
        require(
            r['complete'] and not r['exact_anchor_hits'],
            'complete first-crossing partition',
        )
        require(
            (r['lambda_z'], r['source_cap'], r['depth_cap']) == (lam, M, D),
            'exact finite caps',
        )
        require(
            (r['visits'], r['singleton_rank_checks'], r['singleton_full_windows'])
            == (visits, singles, full),
            'exact source partition traversal',
        )
        require(
            tuple(r['counts'][k] for k in ('first_letter', 'guard', 'rank')) == counts,
            'disjoint source census by certificate type',
        )
        require(
            r['counts']['depth'] == r['counts']['core'] == 0, 'no other source cuts'
        )
        require(
            r['singleton_rank_drops'] == singles,
            'each singleton passes its own rank test',
        )
        rows.append(r)
    return dict(anchors=rows)
