"""Native signed/quinary controls for the new primitive-carry instrument."""
from .core import require
from fractions import Fraction as F

def word(w, z, p, sign, shift):
    """Native (p*x+sign)/2 in the declared coordinate z=x+shift."""
    for b in w:
        z = (p*z+sign+(2-p)*shift)/2 if b == '1' else (z+shift)/2
    return z

def main():
    a = F(73, 81)
    state = lambda z: a * (z + 4) - 4
    for p, sign, shift, expected in ((3,1,F(1),F(0)), (3,-1,F(-1),F(8,81)),
                                    (5,1,F(1),F(26,27)), (5,1,F(1,3),F(200,243))):
        for z in map(F, (-4, 2, 100)):
            require(state(word('110', z, p, sign, shift)) - word('110', state(z), p, sign, shift) == expected, "native I commutator in the declared coordinate")
        print('native I commutator', p, sign, 'z=x+shift', shift, expected)
    require(word('110', F(4), 3, -1, F(-1)) == 4, "signed native z=x-1 I cycle")
    require(F(4) / F(9, 8) < 4, 'controls: F(4) / F(9, 8) < 4')
    print('signed positive cycle defeats the positive-deposit input bound as expected')
    for p, sign, starts in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        for start in starts:
            x = start
            seen = set()
            while x not in seen:
                require(x > 0, 'controls: x > 0')
                seen.add(x)
                x = (p * x + sign) // 2 if x & 1 else x // 2
            require(x == start, 'controls: x == start')
            print('native cycle retained', p, sign, start, len(seen))
    print('ALL CONTROLS PASS; no excluded cycle is ruled out.')
