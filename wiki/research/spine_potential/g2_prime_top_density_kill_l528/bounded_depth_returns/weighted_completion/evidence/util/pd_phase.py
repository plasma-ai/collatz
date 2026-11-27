"""Finite checks for pd extraction, phase completion and balanced forks.

Every theorem check uses explicit failures and remains active under -O.
Infinite statements rely on the retained written proofs, not these samples.
"""

from . import asymmetric_forks, balanced_forks, certificate_geometry, dense_banks
from . import pd_forks, pd_geometry, phase_avoidance, phase_control
from . import phase_lattice, phase_variation
from .common import need


def run():
    cert = certificate_geometry.run()
    need(
        sum(x['nonzero_checks'] for x in cert['certificates']['cofactor']) == 599,
        'complete nonzero certificate sample',
    )
    need(cert['pd']['observed_drops'] == list(range(6)), 'all six pd score drops')
    dense = dense_banks.run()
    need(
        len(dense) == 32 and all(x['source_escape'] for x in dense),
        'all retained dense banks have source escape',
    )
    variation = phase_variation.run()
    phase = phase_lattice.run()
    geometry = pd_geometry.run()
    control = phase_control.run()
    avoid = phase_avoidance.run()
    need(
        avoid['largest_four_gap']
        == '713623846352979940529142984724747568191373312/706965049015104706497203195837614914543357369',
        'exact rotation-independent four-gap witness',
    )
    fork = balanced_forks.run()
    asymmetric = asymmetric_forks.run()
    pd = pd_forks.run()
    return dict(
        lattices=len(phase['lattices']),
        masks=sum(r['masks'] for r in phase['firing']),
        uniform_phase_cells=sum(r['phase_cells'] for r in phase['uniform_firing']),
        last_target_cases=len(phase['unit_jumps']),
        variations=len(variation),
        descents=sum(r['descent_checks'] for r in geometry['descents']),
        packing=len(geometry['packing']),
        control=len(control),
        formal_rank=avoid['pd_phase_rank_bound'],
        contact_precision=fork['canonical_contact_fork']['image']['precision'],
        asymmetric_forks=len(asymmetric),
        pd_forks=len(pd['witnesses']),
        padding=pd['fixed_exit_padding_checks'],
    )
