"""Small independent endpoint and full-carry checks, recomputed from code.

The larger endpoint censuses are not repeated here.  Every failure uses
``need`` and remains active with Python optimization enabled.
"""

from fractions import Fraction

from . import endpoint_compiler as compiler
from .boundary import need


def inverse_endpoints(anchor, f, Q):
    stack = [(anchor, 0, 0, "")]
    out = set()
    states = 0
    while stack:
        a, p, q, word = stack.pop()
        states += 1
        if p == f:
            need(word.endswith("O"), "stop at exactly the f-th O")
            out.add((a, q, word))
            continue
        if q < Q:
            stack.append((2*a, p, q+1, word+"E"))
        if a % 3 == 1:
            stack.append(((2*a+1)//3, p+1, q, word+"O"))
    return out, states


def forward_endpoints(anchor, minimum, f, Q):
    K = Fraction(1)
    for j in range(Q):
        K *= Fraction(2*(minimum+j)-1, 2*(minimum+j)-2)
    upper = 1+(Fraction((anchor-1)*2**(f+Q), 3**f)*K).__floor__()
    out = set()
    for a in range(minimum, upper+1):
        if a % 2 == 0:
            continue
        x, p, q, word = a, 0, 0, ""
        for _ in range(f+Q+1):
            if x == anchor:
                if p == f and q <= Q:
                    out.add((a, q, word[::-1]))
                break
            if p > f or q > Q:
                break
            if x % 2:
                x = (3*x-1)//2
                p += 1
                word += "O"
            else:
                x //= 2
                q += 1
                word += "E"
    return out, upper


def endpoint_differential():
    panels = states = endpoints = 0
    for anchor, minimum in ((14, 9), (20, 20)):
        for f in range(1, 10):
            for Q in range(9):
                inverse, count = inverse_endpoints(anchor, f, Q)
                forward, bound = forward_endpoints(anchor, minimum, f, Q)
                need(inverse == forward,
                     f"independent endpoint difference: {anchor=} {f=} {Q=}")
                need(all(a <= bound for a, q, word in inverse),
                     "E4 contains every inverse endpoint")
                panels += 1
                states += count
                endpoints += len(inverse)
    actual_panels = 0
    for kind, anchor in (("exit14", 14), ("exit20", 20)):
        for f in range(1, 10):
            if (f % 2 == 1) != (kind == "exit14"):
                continue
            delta = (7-3*f)//2 if kind == "exit14" else 4-3*f//2
            root = {"kind": kind, "f": f, "delta": delta, "z": anchor-1}
            for excess in range(1, 25):
                panel = compiler.odd_boundary_candidates(root, excess)
                Q = panel["Q"]
                if not 0 <= Q <= 8:
                    continue
                inverse, _ = inverse_endpoints(anchor, f, Q)
                actual = {(row["a"], row["q"], row["word"])
                          for row in panel["eligible"]}
                need(actual == inverse,
                     f"actual compiler coverage: {root=} {excess=} {Q=}")
                actual_panels += 1
    need((panels, states, endpoints, actual_panels) == (162, 3998, 181, 138),
         "all specified differential panels were exercised")
    return {
        "independent_panels": panels,
        "inverse_states": states,
        "endpoint_records": endpoints,
        "actual_compiler_panels": actual_panels,
    }


def price_cap(root, excess):
    """Compute E3's maximal nonnegative E budget by integer bit length."""
    f, delta = root["f"], root["delta"]
    pmax = f+excess
    coarse_q = (5*f+6*excess)//10
    h = max(0, -delta)
    c = 2**(delta+h)*3**f
    numerator = 3**pmax*2**(36+h)
    denominator = compiler.D*2**pmax*c
    quotient = numerator//denominator
    Q = -1 if quotient == 0 else min(coarse_q, quotient.bit_length()-1)
    if Q >= 0:
        need(numerator >= denominator*2**Q,
             "E3 preserves the greatest allowed Q")
    if Q < coarse_q:
        need(numerator < denominator*2**(Q+1),
             "the next Q has strictly negative leading price")
    return Q


def all_root_height_guards(N, excess, roots):
    minimum_margin = N
    caps = []
    for root in roots:
        f, delta, z = root["f"], root["delta"], root["z"]
        pmax = f+excess
        coarse_q = (5*f+6*excess)//10
        length = pmax+coarse_q
        h = max(0, -delta)
        bmax = (2**length-1)*3**pmax
        constant = (3**pmax*abs(compiler.D-compiler.C0)
                    + compiler.D*(z*2**length+bmax))
        need(N-h > constant.bit_length(),
             "root-level E3 sign guard before any pruning")
        need(N-h > (z*2**length+bmax).bit_length(),
             "root-level full positivity")
        need(N+delta > 0, "root binary exponent is positive")
        need(compiler.root_price_guard(N, root, excess) == constant.bit_length(),
             "compiler guard agrees with the independent full-word bound")
        minimum_margin = min(minimum_margin, N-h-constant.bit_length())
        caps.append(price_cap(root, excess))
    return {
        "roots": len(roots),
        "minimum_binary_margin": minimum_margin,
        "price_caps_checked": len(caps),
    }, caps


def brute_carry(N, root, entry, excess, Q):
    delta = root["delta"]+root["f"]+entry["q"]
    z = entry["a"]-1
    qmax = Q-entry["q"]
    if qmax < 0:
        return 0, []
    stack = [(0, 0, 0, "")]
    states, hits = 0, []
    while stack:
        p, q, b, word = stack.pop()
        states += 1
        length = p+q
        modulus = 3**(p+1)
        # Recompute the full numerator, without the compiler's shrinking
        # residue register or its three carry pruning rules.
        numerator = (2**length*(pow(2, N+delta, modulus)-z)-b) % modulus
        need(numerator % 3**p == 0, "independent whole divisor")
        residue = numerator//3**p
        if (not word or word[-1] == "O") and residue != 0:
            homogeneous = Fraction(
                2**(length+max(delta, 0)), 3**p*2**max(-delta, 0)
            )
            leading = Fraction(2**36, compiler.D)-homogeneous
            constant = (Fraction(compiler.D-compiler.C0, compiler.D)
                        + Fraction(z*2**length+b, 3**p))
            if leading:
                need(N > (abs(constant.numerator)*leading.denominator).bit_length(),
                     "independent original price sign domination")
            if leading > 0 or (leading == 0 and constant > 0):
                hits.append(word)
        # No residue-1, optimistic-price, or exhausted-O-budget E pruning.
        if q < qmax:
            stack.append((p, q+1, 2*b+3**p, word+"E"))
        if p < excess and residue == 0:
            stack.append((p+1, q, 2*b, word+"O"))
    return states, hits


def run_checks():
    """Recompute the retained small comparisons and all root price guards.

    Returns a summary dictionary.  Raises an explicit arithmetic failure if
    a check fails; performs no writes and emits no output.
    """
    differential = endpoint_differential()
    case = compiler.fixed_case()
    N = compiler.N0+compiler.P*case["j"]
    A = 2*N//3+2
    audits = []
    carry_states = carry_panels = compiler_states = endpoint_tests = 0
    for excess, expected_roots in ((12, 119), (24, 285), (32, 395)):
        need(N >= 10*excess+3, "first-departure regime")
        roots = list(compiler.roots(N, A, excess))
        need(len(roots) == expected_roots, "complete specified root list")
        guards, caps = all_root_height_guards(N, excess, roots)
        audits.append({"excess": excess, **guards})
        if excess != 12:
            continue
        for root, expected_cap in zip(roots, caps):
            panel = compiler.odd_boundary_candidates(root, excess)
            need(panel["Q"] == expected_cap,
                 "actual endpoint compiler agrees with independent E3 cap")
            endpoint_tests += panel["tested"]
            for entry in panel["eligible"]:
                actual = compiler.carry_search(
                    N, root, entry, excess, panel["Q"], 1_000_000, float("inf")
                )
                need(actual["complete"] and actual["hit"] is None,
                     "fresh compiler carry tree completes without a payer")
                need(actual.get("unvisited", 0) == 0,
                     "fresh carry result leaves no native branch pending")
                states, hits = brute_carry(N, root, entry, excess, panel["Q"])
                need(not hits, "independent unpruned carry agrees at excess 12")
                carry_states += states
                carry_panels += 1
                compiler_states += actual["nodes"]
    need((endpoint_tests, carry_panels, carry_states, compiler_states)
         == (507, 6, 96, 78), "every retained excess-12 comparison was recomputed")
    return {
        "differential": differential,
        "root_guard_audits": audits,
        "fresh_e12_endpoint_tests": endpoint_tests,
        "independent_e12_carry_panels": carry_panels,
        "independent_e12_carry_states": carry_states,
        "compiler_e12_carry_states": compiler_states,
        "scope": (
            "Fresh small endpoint and excess-12 carry comparisons; fresh root "
            "price guards at excesses 12, 24, and 32; the larger endpoint "
            "censuses are not repeated."
        ),
    }
