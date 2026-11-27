"""A changing-mass three-strand fold with coefficient denominators 2 and 3."""

from .trace_and_binary import phases, require, trace


def family(padding_p, padding_q, height=4, u=3, v=5):
    p, q = tuple(padding_p), tuple(padding_q)
    blocks = ((u,) + p + (v + height - 2,) + q,
              (u - height + 2,) + p + (v + height - 2,) + q,
              (u + 2,) + p + (v - height,) + q)
    word = sum(blocks, ())
    r = trace(word, 3)
    require(r["target"] == (u + 1,) + p + (v - 1,) + q, "family target")
    require(r["c"] == 1 + (1 << (height - 1)), "family odd mass")
    require(len(set(r["Q"])) == 2, "not changing mass")
    if height == 4:
        require(r["gcd"] == 1, "power-three denominator")
    if height == 4 and u == 3 and v == 5 and set(p + q) <= {1, 2}:
        require(r["primitive"], "unique-five primitive source")
    return r
