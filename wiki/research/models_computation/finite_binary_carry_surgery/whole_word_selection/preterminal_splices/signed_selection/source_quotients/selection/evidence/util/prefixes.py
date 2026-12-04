"""Fixed exact unit-prefix counterexamples; no discovery census."""
from .core import need


def follow(x, p):
    w = ''
    for _ in range(p):
        w += str(x % 2)
        x = (3*x+1)//2 if x % 2 else x//2
    return x, w


def run():
    need(follow(25, 5) == (22, '10110') and follow(28, 5) == (26, '00111'),
         'unit nonexpansion counterexample')
    need(follow(248, 8) == (242, '00011111') and follow(249, 8) == (238, '10110110'),
         'unit order counterexample')
    for p, k in ((5, 3), (8, 5)):
        need(3**k < 2**p and p < 2*k, 'counterexample type is contracting and nonterminal-shaped')
