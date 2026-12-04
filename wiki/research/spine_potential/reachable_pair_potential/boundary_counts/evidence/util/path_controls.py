from .checks import require

"""Exact physical guards and source-boundary controls for the counting attack."""
from fractions import Fraction
import json

def prefix(y, steps):
    x, A, B, Q = (y, 1, 0, 1)
    states = [x]
    word = []
    for _ in range(steps):
        odd = x % 2
        word.append(odd)
        if odd:
            A, B = (3 * A, 3 * B + Q)
            x = (3 * x + 1) // 2
        else:
            x //= 2
        Q *= 2
        require(Q * x == A * y + B, 'exact obligation failed')
        states.append(x)
    return dict(source=y, endpoint=x, A=A, B=B, Q=Q, word=word, states=states)

def certificate():
    a, b = (prefix(19, 4), prefix(56, 4))
    require(a['endpoint'] == b['endpoint'] == 11, 'exact obligation failed')
    require(Fraction(a['A'], a['Q']) == Fraction(9, 16), 'exact obligation failed')
    require(Fraction(b['A'], b['Q']) == Fraction(3, 16), 'exact obligation failed')
    left = max(Fraction(a['B'], a['Q']), Fraction(b['B'], b['Q']))
    right = min(Fraction(a['A'] + a['B'], a['Q']), Fraction(b['A'] + b['B'], b['Q']))
    require((right - left) / 9 == Fraction(1, 48), 'exact obligation failed')
    c = prefix(386, 27)
    require(c['endpoint'] == 395 and max(c['states'][:-1]) == 386, 'exact obligation failed')
    require(c['A'] == 129140163 and c['B'] == 3167899642 and (c['A'] < c['Q']), 'exact obligation failed')
    for n in range(1, 200, 2):
        x, y = (prefix(n, 10), prefix(3 * n + 1, 10))
        require(x['endpoint'] == y['endpoint'] and x['A'] == 3 * y['A'], 'exact obligation failed')
    q = prefix(41, 43)
    require(q['endpoint'] == 3077 and max(q['states']) <= 4096, 'exact obligation failed')
    require((3 * 3077 + 1) // 2 == 4616, 'exact obligation failed')
    suppliers = {m: Fraction(4, m * m) * Fraction(4, 3) for m in (3, 5)}
    require(suppliers == {3: Fraction(16, 27), 5: Fraction(16, 75)}, 'exact obligation failed')
    require(1 - Fraction(15, 14) ** 6 < 0, 'exact obligation failed')
    return {'overlap': [a, b], 'overlap_area': '1/48', 'singleton_guard': c, 'common_suffix': q, 'dyadic_input_suppliers': {str(m): str(v) for m, v in suppliers.items()}, 'minus_own_slack_at_5': str(1 - Fraction(15, 14) ** 6), 'power_profile_branch_fixture': dict(N=82, endpoint=41, parents=[82, 27], exit_prefix=prefix(41, 5))}
