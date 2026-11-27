"""Full finite coverage of content bounds and three-return constructions."""
from util import content_bounds, three_returns
from util.checks import require


def run(witnesses):
    content = dict(
        corrections=content_bounds.power_content(),
        composite_forms=content_bounds.full_composite_forms(),
        suffix=content_bounds.suffix_tests(),
        finite_content=content_bounds.exact_content_distribution(),
        recurrence=content_bounds.collision_tests(),
        shadows=content_bounds.shadow_tests(),
    )
    require(len(content['corrections']['repeated_cross_level']) == 18,
            'three control maps times six repeated-composite parameters')
    require(len(content['suffix']['injective_suffixes']) == 36,
            'three control maps times twelve exhaustive suffix lengths')
    require(len(content['suffix']['conditional_congruences']) == 32,
            'eight suffix lengths times four fixed prefixes')
    require(len(content['recurrence']) == 24 and
            all('no_collision_in_test' not in row for row in content['recurrence']),
            'six moduli times four simultaneous-contact specifications')
    lattice = dict(
        phase=three_returns.phase_tests(),
        merging=three_returns.merging_tests(),
        subsets=three_returns.subset_tests(),
        shallow_anisotropy=three_returns.anisotropy_family(),
    )
    require(lattice['phase']['rank_checks'] == 672,
            'declared arbitrary-triple rank valuation coverage')
    phase = lattice['phase']['projected_lattices']
    require(len(phase) == len(witnesses['phase_triples']) == 24,
            'three actual orbit segments times eight odd moduli')
    for got, expected in zip(phase, witnesses['phase_triples'], strict=True):
        require(all(got[k] == v for k, v in expected.items()),
                'retained triple, original seed, modulus and exact index')
    for got, expected in zip(lattice['shallow_anisotropy'],
                             witnesses['anisotropy_parameters'], strict=True):
        require(all(got[k] == v for k, v in expected.items()),
                'retained compact exponent of the actual pd family')
    for got, expected in zip(lattice['subsets'], witnesses['additive_relations'],
                             strict=True):
        require(got['seed'] == expected['seed'] and
                got['start_cut'] == expected['start_cut'] and
                [list(pair) for pair in got['support']] == expected['support'] and
                got['shifted_sums'] == expected['shifted_sums'],
                'retained same-seed relation and its failed future shifts')
    return dict(content=content, lattices=lattice)
