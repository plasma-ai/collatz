"""Exact finite edge and block checks; no infinite ordinary-source supplier."""

from fractions import Fraction
from itertools import product


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def carry(word, q=3, b=1):
    c = 0
    for i, letter in enumerate(word):
        if letter == "1":
            c = q * c + b * 2**i
    return c


def step(x, q=3, b=1):
    return (q * x + b) // 2 if x % 2 else x // 2


def literal(x, word, q=3, b=1):
    for a in word:
        need(x % 2 == int(a), "nonliteral word")
        x = step(x, q, b)
    return x


def return_row(u, v, c, q=3, b=1):
    a, ell = u.count("1"), len(u)
    need((a, ell) == (v.count("1"), len(v)), "unequal slopes")
    cu, cv = carry(u, q, b), carry(v, q, b)
    need(2 * cv == cu + c * (q**a - 2**ell), "return identity")
    return dict(u=u, v=v, c=c, A=a, L=ell, Cu=cu, Cv=cv,
                multiplier=str(Fraction(q**a, 2**ell)),
                mismatches=sum(x != y for x, y in zip(u, v)),
                kappa_input=str(Fraction(cu, q**a - 2**ell)),
                kappa_output=str(Fraction(cv, q**a - 2**ell)))


def graph_test(radius=7, width=8, q=3, b=1, forbidden=None):
    """Construct labels by solving for c', rather than scanning c'."""
    edge = {}
    by_word = {}
    for ell in range(1, width + 1):
        groups = {}
        for bits in product("01", repeat=ell):
            w = "".join(bits)
            groups.setdefault(w.count("1"), []).append((w, carry(w, q, b)))
        for a, words in groups.items():
            need(len({c for _, c in words}) == len(words), "carry collision")
            for u, cu in words:
                by_word[u] = {}
                for c in range(-radius, radius + 1):
                    if c % 2 != int(u[0]):
                        continue
                    for v, cv in words:
                        p = cu + q**a * c - 2 * cv
                        if p % 2**ell == 0 and abs(p // 2**ell) <= radius:
                            cp = p // 2**ell
                            edge.setdefault(c, []).append((u, cp, v))
                            by_word[u].setdefault(c, set()).add(cp)
    need(all(cp == 0 for _, cp, _ in edge.get(0, ())), "zero offset not absorbing")
    if forbidden is None:
        forbidden = "0000111111110101"
    frontiers = []
    for j in range(width):
        reach = {j: {c for c in edge if c % 2 == int(forbidden[j])}}
        accepted = False
        for i in range(j, len(forbidden)):
            for c in tuple(reach.get(i, ())):
                for u, cp, _ in edge[c]:
                    rem = forbidden[i:]
                    if len(rem) <= len(u) and u.startswith(rem):
                        accepted = True
                    elif rem.startswith(u):
                        ni = i + len(u)
                        if cp % 2 == int(forbidden[ni]):
                            reach.setdefault(ni, set()).add(cp)
        need(not accepted, "claimed forbidden factor has a relaxed parse")
        frontiers.append(dict(first_boundary=j, reached_positions=sorted(reach),
                              last_position=max(reach)))
    return dict(radius=radius, width=width, q=q, b=b, forbidden=forbidden,
                edges=sum(map(len, edge.values())), frontiers=frontiers)
