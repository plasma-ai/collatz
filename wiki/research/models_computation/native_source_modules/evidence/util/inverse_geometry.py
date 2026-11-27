"""Complete declared finite domains for source envelopes and endpoint refresh.

All generated rows are checked afresh and passed in memory to the separate
whole-pair checks. No output JSON or private scratch file is an input.
"""

from pathlib import Path

from util import (
    projective_envelope,
    wide_contact,
    anchor_selection,
    terminal_width,
    geometry_checks,
    endpoint_refresh,
    refresh_balanced,
    refresh_projection,
    rank_acquisition,
    refresh_checks,
    terminal_certificates,
)


def run():
    result = {}
    for key, generator in [
        ('projective', projective_envelope.run),
        ('wide', wide_contact.run),
        ('anchors', anchor_selection.run),
        ('terminal_width', terminal_width.run),
    ]:
        result[key] = generator()
        print(f'Exact inverse geometry: {key} complete.', flush=True)
    geometry_checks.run(
        result['projective'],
        result['wide'],
        result['anchors'],
        result['terminal_width'],
    )
    base = Path(__file__).resolve().parents[1]
    result['rectangular'] = terminal_certificates.run(base)
    print('All 139 exact rectangular certificates reconstructed.', flush=True)
    result['refresh'] = endpoint_refresh.run()
    result['near_balanced'] = refresh_balanced.run()
    result['projection'] = refresh_projection.run(result['refresh'])
    print(
        'Endpoint refresh, near-balanced rows and full head progressions complete.',
        flush=True,
    )
    result['acquisition'] = rank_acquisition.run()
    refresh_checks.run(
        result['refresh'],
        result['near_balanced'],
        result['rectangular'],
        result['acquisition'],
        result['projection'],
    )
    print(
        'Literal rank acquisition, controls and separate full-pair checks pass.',
        flush=True,
    )
    return result
