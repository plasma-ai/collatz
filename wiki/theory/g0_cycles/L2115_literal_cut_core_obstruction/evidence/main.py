"""L2115 exact cut-core controls; finite scope and command in evidence/_index.md."""

from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import importlib.util


WIKI = Path(__file__).resolve().parents[4]
HELPER = WIKI / "research/g0_cycles/coupled_height_excursions/evidence/util/regrouping.py"
spec = importlib.util.spec_from_file_location("regrouping", HELPER)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


@lru_cache(None)
def affine(word):
    out = (1, 0, 1)
    for letter in word:
        out = mod.after(out, {"A": mod.A, "B": mod.B}[letter])
    return out


def count(word):
    return 12 * word.count("A") + 10 * word.count("B")


def c3(v0, core):
    return 3 ** (2 * v0) > 720**2 * core**2 * v0**30


def c2(v0, least, core):
    value = v0 + least
    return 2 ** (47 * value + 48 * v0) > (720**2 * core**2 * value**30) ** 30


@lru_cache(None)
def predecessors(u, v):
    """Every inverse of the four concatenation moves, with no power rule."""
    out = {(u, v)}
    if len(u) > len(v):
        if u.startswith(v):
            out.update(predecessors(u[len(v):], v))
        if u.endswith(v):
            out.update(predecessors(u[:-len(v)], v))
    if len(v) > len(u):
        if v.startswith(u):
            out.update(predecessors(u, v[len(u):]))
        if v.endswith(u):
            out.update(predecessors(u, v[:-len(u)]))
    return frozenset(out)


def scaled(f, forcing):
    p, c, q = f
    return p, c * forcing, q


def apply(f, value):
    p, c, q = f
    return (p * value + c) / q


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    # The exact exponential comparisons used in both universal estimates.
    require(61**14 < 3 * 60**14, "3^v/v^14 increases for v >= 60")
    require(2**95 < 3**60, "C2 exponential comparison")
    for v in range(60, 1001):
        require(3 * v**14 > (v + 1) ** 14, "monotonicity sample")

    words = [
        "A" + "B" * 14,
        "A" + "B" * 12 + "A" + "B" * 14 + "A" + "B" * 16,
        ("A" + "B" * 13) * 3 + ("A" + "B" * 14) * 4,
    ]
    records = []
    for word in words:
        p, c, q = affine(word)
        conductor = q - p
        require(conductor > 0, "positive rational closure")
        source = Fraction(c, conductor)
        forcing = source.denominator
        require(forcing > 1, "control lacks ordinary unit source")
        y0 = source * forcing
        y = y0
        for letter in word:
            require(y.denominator == 1 and y > 0, "ordinary scaled boundary")
            y = apply(scaled(affine(letter), forcing), y)
        require(y == y0, "scaled cycle closes")
        total = count(word)
        require(720 * total**14 * conductor > 3**total, "finite Rhin consequence")
        checked_pairs = set()
        for cut in range(1, len(word)):
            u, v = word[:cut], word[cut:]
            f, g = scaled(affine(u), forcing), scaled(affine(v), forcing)
            cut_value = apply(f, y0)
            kap = mod.cross(f, g)
            require(kap == conductor * (cut_value - y0), "integer cut identity")
            if not kap:
                continue
            core = mod.core(kap)
            require(core % conductor == 0, "full conductor survives 2/3 cancellation")
            for uu, vv in predecessors(u, v):
                key = uu, vv
                if key in checked_pairs:
                    continue
                checked_pairs.add(key)
                small_core = mod.core(mod.cross(scaled(affine(uu), forcing), scaled(affine(vv), forcing)))
                require(small_core == core, "reverse concatenation preserves core")
                v0 = count(uu + vv)
                require(v0 <= total, "combined physical count decreases")
                if v0 >= 60:
                    require(not c3(v0, small_core), "C3 fails after context removal")
                    least = min(count(uu), count(vv))
                    if v0 + least <= total:
                        require(not c2(v0, least, small_core), "C2 fails after context removal")
        records.append({"macros": len(word), "physical_count": total,
                        "forcing_bits": forcing.bit_length(),
                        "reverse_pairs": len(checked_pairs)})

    # Power extraction changes the core; it is deliberately NOT covered by
    # the inverse-concatenation result.
    u, v = "A" + "B" * 13, "A" + "B" * 14
    seed_core = mod.core(mod.cross(affine(u), affine(v)))
    cut_core = mod.core(mod.cross(affine(u * 3), affine(v * 4)))
    pu, cu, qu = affine(u)
    pv, cv, qv = affine(v)
    gu = (pu**3 - qu**3) // (pu - qu)
    gv = (pv**4 - qv**4) // (pv - qv)
    require(cut_core == seed_core * gu * gv, "power factor is removed, not preserved")
    require(c3(count(u + v), seed_core), "known compressed unit-forcing pair passes C3")

    require([r["reverse_pairs"] for r in records] == [41, 79, 136], "complete finite reverse-pair coverage")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
