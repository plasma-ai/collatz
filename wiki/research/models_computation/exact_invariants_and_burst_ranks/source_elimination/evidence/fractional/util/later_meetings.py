"""Apply the two new guarded constructors at later fixed-source Q meetings.

The observation window ends at the first existing forward 8/9 contraction.
This tests the proposed repair on the two exact originals; it is not coverage.
"""
from .common import OUTPUT, record_check

import json
from pathlib import Path

from .parents import pi, q, rho, v3

CHECKS = 0


def check(ok, context):
    global CHECKS
    CHECKS += 1
    record_check(ok, locals().get('why', locals().get('reason', locals().get('context', 'exact predicate'))))
    if not ok:
        raise AssertionError(context)


def q_power(x, k):
    for _ in range(k):
        x = q(x)
    return x


def case(ell, original_d):
    original = 3**original_d
    R = original+1
    target = pi(original)
    candidates = []
    hits = []
    for clock in range(513):
        rank = rho(target)
        if 9*rank <= 8*R:
            return {'ell': ell, 'd': original_d, 'u': 1,
                    'first_forward_contraction_clock': clock,
                    'candidate_meetings': candidates, 'new_reducing_certificates': hits}
        n = rank-1
        # The merger proof uses only these weaker guards, not a packet word.
        if n % 3 == 0 and n % 8 == 3:
            d, u = v3(n)
            for family in ('M', 'X1'):
                if family == 'M':
                    N = 4**(d+2)*u+5
                    ancestor_clock = d+2
                else:
                    N = 96*4**d*u+33
                    ancestor_clock = d+1
                S, unit = v3(N)
                if S == 0:
                    continue
                parent = (S, unit)
                check(q_power(parent, ancestor_clock) == target,
                      ('same actual forward meeting', clock, family))
                accepted = 9*rho(parent) <= 8*R
                row = {'forward_clock': clock, 'family': family,
                       'local_d': d, 'S': S, 'ancestor_clock': ancestor_clock,
                       'contracts_original': accepted}
                candidates.append(row)
                if accepted:
                    hits.append(row)
        target = q(target)
    return {'ell': ell, 'd': original_d, 'u': 1,
            'first_forward_contraction_clock': None, 'checked_through': 512,
            'candidate_meetings': candidates, 'new_reducing_certificates': hits}


def main():
    rows = [case(3, 5643), case(4, 50443)]
    result = {'scope': 'Fixed-original later-meeting first test; stopping at old forward contraction.',
              'checks': CHECKS, 'hard': rows}
    (OUTPUT/'later_meetings.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
