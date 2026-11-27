"""Exact shortcut maps, least-residue tapes, and optimization-safe checks."""

from fractions import Fraction as F
from tools import Checker

CHECKS = Checker(quiet=True)

def require(ok, message):
    if not CHECKS.check(message, bool(ok)):
        raise ValueError(message)

class Map:
    """Shortcut map x -> (Q x + c)/2 on odd x, x/2 on even x, with the
    shifted coordinate Y = y + sh in which odd steps carry no deposit."""

    def __init__(self, name, Q, c):
        self.name, self.Q, self.c = (name, Q, c)
        self.sh = F(c, Q - 2)

    def step(self, y):
        return (self.Q * y + self.c) // 2 if y % 2 else y // 2

    def mu(self, e):
        return F(self.Q, 2) if e else F(1, 2)

    def eps(self, e):
        return F(0) if e else self.sh / 2

class Tape:

    def __init__(self):
        self.word, self.odd, self.pnum, self.residue, self.endpoint = ([], 0, 1, 0, 0)

    @property
    def t(self):
        return len(self.word)

    def append(self, e):
        t = self.t
        if self.endpoint % 2 != e:
            self.residue += 1 << t
            self.endpoint += self.pnum
        self.endpoint = (3 * self.endpoint + 1) // 2 if e else self.endpoint // 2
        self.word.append(e)
        self.odd += e
        self.pnum *= 3 ** e

    def block(self, w):
        for e in w:
            self.append(e)

    def filler(self):
        thr = (self.t + 1) ** 4 << self.t
        self.block((1, 1, 0) if self.pnum < thr else (1, 0))
