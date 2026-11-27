"""Root and local-image controls for lossless periodic-column compression."""

from pathlib import Path

import phase_compression as pc
from flint import fmpq as Q

require = pc.require
HERE = Path(__file__).resolve().parent


def run(name, ds, gs, M, period, R, left, right, multiplier=3, eta=1):
    degree = 12
    contacts = 1
    start = 12
    _, C, E, W = pc.make_data(ds, gs, degree, contacts, start, multiplier, eta)
    keep, replace = pc.compression(C, E, W, left, right, period, Q(R))
    CC = [[row[i] for i in keep] for row in C]
    EE = [[row[i] for i in keep] for row in E]
    WW = [W[i] for i in keep]
    full = pc.norm_hull(C, E, W)
    sub = pc.norm_hull(CC, EE, WW)
    require(full['rank'] == sub['rank'], "full['rank'] == sub['rank']")
    require(
        {tuple(r['point']) for r in full['hull']}
        == {tuple(r['point']) for r in sub['hull']},
        "{tuple(r['point']) for r in full['hull']} == {tuple(r['point']) for r in sub['hull']}",
    )
    before = pc.image_data(C, E, Q(M))
    after = pc.image_data(CC, EE, Q(M))
    require(before == after, 'before == after')
    residue = pc.qh.source_residue(ds, gs, 180, multiplier, eta)
    require(residue == M % (1 << 180), 'residue == M % (1 << 180)')
    if sub['rank'] == 2:
        root_charge = sum((abs(row[0] - M * row[1]) for row in sub['rows']))
        require(root_charge >= 1 + M, 'root_charge >= 1 + M')
        require(
            root_charge == sum((abs(row[0] - M * row[1]) for row in full['rows'])),
            "root_charge == sum((abs(row[0] - M * row[1]) for row in full['rows']))",
        )
    else:
        require(
            all(
                (
                    point['point'][0] * M + point['point'][1] == 0
                    for point in sub['hull']
                )
            ),
            "all((point['point'][0] * M + point['point'][1] == 0 for point in sub['hull']))",
        )
        root_charge = None
    out = dict(
        name=name,
        source=M,
        multiplier=multiplier,
        eta=eta,
        kept=keep,
        vertices=len(sub['hull']),
        local_image=before,
        zero_root_charge=str(root_charge),
        replacement=[[str(x) for x in row] for row in replace],
    )
    print(name, 'kept', len(keep), 'rank', sub['rank'], 'image', before, flush=True)
    return out
