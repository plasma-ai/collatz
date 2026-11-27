"""Exact control for finite-completion-only attempts to bound delay.

Uses the already proved formal tapes of L4551/L4559. This verifies the
new size-admissible initial values and explicitly detects failed literal
integrality. It does not construct an ordinary infinite orbit.
"""
from fractions import Fraction as F
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def need(value, message):
    if not value:
        raise ValueError(message)


def first_nonliteral(n, bits):
    for t, bit in enumerate(bits):
        if n % 2 != int(bit):
            return t
        n = (3*n+1)//2 if bit == '1' else n//2
    raise ValueError('control incorrectly became a literal finite prefix')


def main(config, output):
    need(3**112 > 2**177, 'stage multiplier lower bound')
    need(2*2**(88*68) < 3**(56*68), 'geometric reciprocal estimate')
    M = 2**config["formal_exponent"]
    n, m = 4*M-1, M-1
    need(F(M+10, 4*M) < F(9, 10), 'uniform strict completion budget')
    # For every INTEGER u, (u-112)(u-113)>=0. Its polynomial identity
    # proves the uniform height bound, rather than extrapolating this sample.
    for u in range(68, 1025):
        sigma = (u-68)*(u+67)//2
        need(4*(56*u)-2*sigma == 4*4303-(u-112)*(u-113),
             'exact quadratic identity')
        need(F(sigma, 2)+4304 >= 56*u+1, 'all-stage size margin')
        need(max(21*(u+1)+1, 35*u-1) <= 56*u, 'input run-length bound')
    xword = '1'*(21*68)+'0'+'1'*(35*68-1)+'0'*(32*68-1)+'1'
    yword = '1'*(56*68)+'0'*(32*68)
    failures = [first_nonliteral(n, xword), first_nonliteral(m, yword)]
    need(failures == [1428, 3808], 'literal parity failure locations')
    payload = dict(initial_shifted_input='4*2^4304',
                   initial_shifted_output='2^4304',
                   uniform_normalized_cost_upper='(2^4304+10)/(4*2^4304) < 9/10',
                   uniform_formal_size_margin='log2(value+1) >= formal depth + 1',
                   nonliteral_first_times=failures,
                   finite_polynomial_checks=1025-68,
                   scope='Formal positive-real branch histories with finite completion and opposite H2/H1 horns. Both initial values are integers, but the designated parities cease to be literal at the recorded times. No ordinary divergent pair.')
    (output/'completion_delay_control.json').write_text(json.dumps(payload, indent=2)+'\n')
    print(json.dumps(payload))
