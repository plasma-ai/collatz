"""Short exact paths supporting the early-bit and paired-state examples."""
import json
from fractions import Fraction as F
from pathlib import Path

from support import info, replay, require, source


def step(state, bit):
    j, q = state
    require(q.denominator % 2 == 1, "odd residual denominator")
    out = (bit + q.numerator % 2) % 2
    jj = j + out - bit
    qq = (3**out * q + out - F(3)**jj * bit) / 2
    require(qq.denominator % 2 == 1, "next odd residual denominator")
    return jj, qq


def run():
    data = json.loads((Path(__file__).resolve().parents[1] /
                       "assets/head_witness.json").read_text())
    w, v = data["w"], data["head"]
    state = (0, F(4))
    for bit in map(int, w[6:]):
        state = step(state, bit)
    require(state == (0, 0), "raw trigger reaches the joining state")
    mixed = []
    for block, constant in (("110", 71), ("101", 77)):
        original, incoming = block + w, "11" + v
        n = source(original)
        require((27*n + constant) % 64 == 0, "changed early-bit guard")
        m = (27*n + constant) // 64
        require(0 < m < n, "changed early-bit physical improvement")
        x = replay(n, original)
        require(replay(m, incoming) == x, "changed early-bit join")
        length, count, carry = info(incoming)
        require(2**length*x-carry == 3**count*m, "complete changed-bit conductor")
        mixed.append({"original_block": block, "source": n, "donor": m})
    word = "110"*3 + "101"*25
    state = (-1, F(-16, 3))
    for bit in map(int, word[3:]):
        state = step(state, bit)
    require(state[0] == 20, "paired drift need not stay negative")
    return {"raw_trigger_extra_steps": len(w)-6,
            "changed_heads": mixed, "positive_drift": state[0]}
