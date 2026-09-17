"""Shared exact-arithmetic core for the L247 attack legs.

Fresh implementation written by the independent verifier from the pinned claim
statement and proof (pin 516e138917a80a8d9eecd321dd40236f87efafa1).  The
deterministic SEARCH POLICY constants (z0 = 2^60 + 6, ladder step
((2^60)//64//12)*12, greedy lowest-l bump with l <= 6, 64 ladder tries,
no bump ever applied to the chain end z, final stage doubled once) are
part of the committed exhibits' deterministic spec and are therefore
taken from the pinned evidence; every line of code here is written
fresh.  Exact-arithmetic discipline: Python big integers and
fractions.Fraction only — no float touches any verdict path.
"""

from fractions import Fraction

N0 = 1 << 60


def v2(n):
    """2-adic valuation of a nonzero integer."""
    assert n != 0
    return (n & -n).bit_length() - 1


def T(x):
    """Shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def C(x):
    """Charter map (for the T/C fence leg)."""
    return 3 * x + 1 if x & 1 else x // 2


def horizon_k(x):
    return x.bit_length() - 1


def hop(x):
    y = x
    for _ in range(horizon_k(x)):
        y = T(y)
    return y


def hop_affine(x):
    """One-shot affine-window evaluation of hop(x).

    Walks the window once to collect the parity word, accumulates the
    exact affine map (a, c, e): T^k(x) = (a*x + c) / 2^e, then evaluates
    it in ONE shot and cross-checks the affine invariants (a = 3^odd,
    e = k, exact divisibility).  A different arithmetic route than
    repeated single-step application: a wrong-branch or off-by-one bug
    in either route breaks the equality.
    """
    k = horizon_k(x)
    a, c, e = 1, 0, 0
    y = x
    odd = 0
    for _ in range(k):
        if y & 1:
            a, c, e = 3 * a, 3 * c + (1 << e), e + 1
            odd += 1
        else:
            e += 1
        y = T(y)
    num = a * x + c
    assert a == 3 ** odd and e == k
    assert num % (1 << e) == 0
    val = num >> e
    assert val == y
    return val


def reads(x):
    """U_PRIMARY read vector (nu2(x), nu2(x+1), nu2(x-1), nu2(x+3), nu2(3x+1))."""
    return (v2(x), v2(x + 1), v2(x - 1), v2(x + 3), v2(3 * x + 1))


def gamma_table(m):
    """The committed gamma table of the pinned evidence (m in {0, 2, 4})."""
    return [Fraction((5 * c + 3) % 11 - 5, 2) for c in range(1 << m)]


# --------------------------------------------------------- fresh constructor


def steer_to_unit_child(v, steps):
    """Double v until v mod 9 in {2, 8}; the claim says <= 3 doublings."""
    n = 0
    while v % 9 not in (2, 8):
        assert v % 3 != 0, "steering left the units mod 3"
        v, steps, n = v << 1, steps + 1, n + 1
        assert n <= 3, "mod-9 steering exceeded 3 doublings"
    return v, steps


def run_stage(head, n0, final_double, stats):
    """One backward stage from head; returns the landed x or None on jam/floor."""
    v, steps = head, 0
    d = v.bit_length() - 1
    deep_run = 0
    while d > 0:
        v, steps = steer_to_unit_child(v, steps)
        assert v % 3 == 2
        u, rem = divmod(2 * v - 1, 3)
        assert rem == 0 and u & 1 and u % 3 != 0
        drop = v.bit_length() - u.bit_length()
        assert drop in (0, 1), "backstep bitlen drop outside {0, 1}"
        dd = -(drop + 1)
        if d + dd < 0:
            return None                      # jam: forced deep at d = 1
        v, steps, d = u, steps + 1, d + dd
        assert d == v.bit_length() - steps - 1, "stage deficit invariant broken"
        if dd == -2:
            deep_run += 1
            assert deep_run <= 2, "three consecutive deep steps (27<32 lemma)"
            stats["max_deep"] = max(stats["max_deep"], deep_run)
        else:
            deep_run = 0
    assert v & 1
    if final_double:
        v, steps = v << 1, steps + 1
        assert v % 4 == 2
    if v < n0:
        return None                          # floor rejection
    assert v.bit_length() - 1 == steps       # d = 0: k(x) = steps exactly
    return v


def build_chain(z, r, n0, stats, l_max=6):
    """Backward chain of length r ending at z; z is NEVER bumped."""
    assert z >= n0 and z % 4 == 2 and z % 3 != 0
    chain = [z]
    for s in range(r):
        head = chain[0]
        for l in range(l_max + 1):
            if l and s == 0:
                return None                  # the chain end z is never bumped
            x = run_stage(head << (2 * l), n0, s == r - 1, stats)
            if x is not None:
                stats["max_l"] = max(stats["max_l"], l)
                chain[0] = head << (2 * l)
                chain.insert(0, x)
                break
        else:
            return None
    return chain


def build_chain_ladder(r, n0, stats, tries=64):
    """Deterministic z-ladder (preserves z mod 12, hence 2 mod 4 and unit mod 3)."""
    z = (1 << 60) + 6
    step = ((1 << 60) // tries // 12) * 12
    for attempt in range(1, tries + 1):
        chain = build_chain(z, r, n0, stats)
        if chain is not None:
            stats["max_z_attempts"] = max(stats["max_z_attempts"], attempt)
            return chain
        z += step
    raise AssertionError(f"z-ladder exhausted at r = {r}")


class Legs:
    """Tiny check aggregator: prints PASS/FAIL per check, exits by count."""

    def __init__(self):
        self.failures = 0
        self.count = 0

    def check(self, label, ok):
        self.count += 1
        print(("PASS" if ok else "FAIL") + f"  {label}")
        if not ok:
            self.failures += 1

    def finish(self):
        print(f"{self.count - self.failures}/{self.count} checks pass")
        return 1 if self.failures else 0
