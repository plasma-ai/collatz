"""Exact finite obligations for complete components and mixed closing repairs."""

from fractions import Fraction

from .support import require


def endpoint_control():
    """The minimum bound is valid; the bound at a specified phase is not."""
    word = [11]*100 + [16]*115
    slope, intercept = Fraction(1), Fraction(0)
    for t in word:
        lam = Fraction(3**t, 2**(t+8))
        slope, intercept = lam*slope, lam*intercept + Fraction(1, 8)
    require(0 < slope < 1, 'endpoint control has positive closing denominator')
    start = intercept/(1-slope)
    bound = len(word)/(8*(1-slope))
    value = start
    values = []
    for t in word:
        values.append(value)
        value = Fraction(3**t, 2**(t+8))*value + Fraction(1, 8)
    require(value == start, 'endpoint control closes exactly')
    require(start > 2**156 and bound < 199 and start > bound,
            'specified-phase forcing estimate fails')
    require(Fraction(19009, 10000) < min(values) < Fraction(19010, 10000),
            'endpoint control minimum interval')
    require(min(values) <= bound, 'correct cyclic-minimum estimate survives')
    product = Fraction(1)
    for value in values:
        require(value > Fraction(1, 8), 'positive cyclic product factors')
        product *= 1-Fraction(1, 8)/value
    require(product == slope, 'full cyclic product identity')


def run():
    from .complete_component_checks import run as components
    from .two_run_checks import run as two_runs
    from .grouped_residue_checks import run as grouped_residues
    from .paired_block_checks import run as paired_blocks
    from .run_gap_control_checks import run as termwise
    from .product_gap_control_checks import run as product_gaps

    components()
    two_runs()
    grouped_residues()
    paired_blocks()
    termwise()
    product_gaps()
    endpoint_control()
    print('complete-return and mixed-closing finite obligations passed')
