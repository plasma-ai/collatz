"""Exact finite calibrations of the terminal-padding progression theorem."""

from util.deep_sources import require, step, terminal_padding


def run_checks():
    require(10**4 < (1 << 7) * 3**4, 'literal drift exponent')
    require(step(1, 3, -1) == (1, 1), 'minus terminal valuation is one')
    require(step(1, 5, 1) == (3, 1), 'five terminal state is not fixed')
    return {'padding': [terminal_padding(y) for y in (3, 27, 1723519)]}
