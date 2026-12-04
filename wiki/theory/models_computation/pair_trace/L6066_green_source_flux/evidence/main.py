"""Exact finite checks for L6066.

Run from the repository root with uv run --no-sync python -O and this path.
Full and quick modes coincide. Expected under one minute and 1 GiB.
Uses integer and Fraction arithmetic for all decisive checks.
General statements rely on the written proof, not the finite cases.
Dependencies: Python standard library and repository evidence helpers.
"""
from collections import deque
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def step(n, p=3):
    return (p * n + 1) // 2 if n % 2 else n // 2


def weight(n, p=3):
    return F(p if n % 2 else 1, 2) ** 2


def alpha(n, p=3):
    return weight(n, p) * F(n, step(n, p)) ** 2


def solve(B, p, base=None):
    """Exact finite resolvent at s=2, arbitrary rational forcing."""
    total = ([F(0)] + [F(1)] * B) if base is None else list(base)
    target = [0] * (B + 1)
    indegree = [0] * (B + 1)
    for y in range(1, B + 1):
        z = step(y, p)
        if z <= B:
            target[y] = z
            indegree[z] += 1
    queue = deque(y for y in range(1, B + 1) if indegree[y] == 0)
    while queue:
        y = queue.popleft()
        z = target[y]
        if z:
            total[z] += weight(y, p) * total[y]
            indegree[z] -= 1
            if not indegree[z]:
                queue.append(z)
    seen = set()
    for start in range(1, B + 1):
        if not indegree[start] or start in seen:
            continue
        cycle = []
        y = start
        while y not in seen:
            seen.add(y)
            cycle.append(y)
            y = target[y]
        require(y == start, "cycle peeling")
        clock = F(p ** sum(z % 2 for z in cycle), 2 ** len(cycle))
        require(clock < 1, "positive cycle contraction")
        accum = F(0)
        for y in cycle:
            accum = total[target[y]] + weight(y, p) * accum
        total[start] = accum / (1 - clock**2)
        for y in cycle[:-1]:
            total[target[y]] += weight(y, p) * total[y]
    incoming = [F(0)] * (B + 1)
    for y in range(1, B + 1):
        if target[y]:
            incoming[target[y]] += weight(y, p) * total[y]
    force = ([F(0)] + [F(1)] * B) if base is None else base
    require(all(total[z] == force[z] + incoming[z] for z in range(1, B + 1)),
            "exact resolvent rows")
    return total


def balance(g, B, p):
    """Signed finite-volume balance for a containing height cutoff."""
    C = len(g) - 1
    f = [F(0)] + [g[y] / y**2 for y in range(1, C + 1)]
    dissipation = sum((1 - alpha(y, p)) * f[y]
                      for y in range(1, B + 1))
    outward = sum(alpha(y, p) * f[y] for y in range(1, B + 1)
                  if step(y, p) > B)
    inward = sum(f[y] for y in range(B + 1, min(2 * B, C) + 1)
                 if y % 2 == 0)
    source = sum(F(1, y**2) for y in range(1, B + 1))
    require(dissipation + outward - inward == source, "signed flux identity")
    return dict(dissipation=dissipation, outward=outward,
                inward=inward, source=source, signed=outward-inward)


def first_exit(m, B, p):
    """Return survival mass at the first exit, or zero for an inside cycle."""
    seen = set()
    x, mass, clock, count = m, F(1), F(1), 0
    while x <= B and x not in seen:
        seen.add(x)
        mass *= alpha(x, p)
        clock *= F(p if x % 2 else 1, 2)
        x = step(x, p)
        count += 1
    if x <= B:
        return F(0), None
    require(mass == (clock * F(m, x))**2, "first-exit telescoping")
    return mass, dict(source=m, endpoint=x, length=count, clock=clock)


def replay(m, word, p=3):
    states = [m]
    clock, carry, denominator, numerator = F(1), 0, 1, 1
    for b in word:
        x = states[-1]
        require(x % 2 == int(b), "actual word guard")
        if b == "1":
            numerator *= p
            carry = p * carry + denominator
        denominator *= 2
        clock *= F(p if x % 2 else 1, 2)
        states.append(step(x, p))
    require(denominator * states[-1] - carry == numerator * m,
            "entire incoming conductor")
    return dict(source=m, states=states, clock=clock, carry=carry,
                denominator=denominator, conductor=numerator,
                normalized_survival=(clock * F(m, states[-1]))**2)


def word_count(B, word, p):
    P, C, D = 1, 0, 1
    for bit in word:
        if bit == "1":
            P *= p
            C = p*C + D
        D *= 2
    m0 = (-C * pow(P, -1, D)) % D or D
    x0, rem = divmod(P*m0 + C, D)
    require(rem == 0, "least positive realizer integral endpoint")
    require(0 < x0 < P if P > 1 else x0 == 1,
            "canonical endpoint below its conductor, with all-even exception")
    require(replay(m0, word, p)["states"][-1] == x0, "least realizer parity")
    count = max(0, (B-x0)//P + 1)
    require(-1 < count-F(B,P) < 1, "signed integer rounding bound")
    return F(P, D)**2, count, count-F(B,P)


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    (HERE / "output").mkdir(exist_ok=True)
    finite = []
    for p in (3, 5):
        C = 255
        large = solve(C, p)
        for x in range(p, C+1, p):
            dyadic_sum, y, k = F(0), x, 0
            while y <= C:
                dyadic_sum += F(1,4**k)
                y *= 2
                k += 1
            require(large[x] == dyadic_sum, "no-odd-predecessor dyadic formula")
        for B in (16, 31, 64, 127):
            small = solve(B, p)
            forcing = [F(0)] + [large[2*z] / 4 if B < 2*z <= C else F(0)
                               for z in range(1, B + 1)]
            correction = solve(B, p, forcing)
            require(all(large[z] - small[z] == correction[z]
                        for z in range(1, B + 1)), "exact boundary resolvent")
            flow = balance(large, B, p)
            loss = sum((1 - alpha(y, p)) * small[y] / y**2
                       for y in range(1, B + 1))
            exit_mass = sum(F(1, m**2) * first_exit(m, B, p)[0]
                            for m in range(1, B + 1))
            source = sum(F(1, m**2) for m in range(1, B + 1))
            require(loss + exit_mass == source, "first-exit mass certificate")
            finite.append(dict(p=p, B=B, C=C, flow=flow,
                               exit_mass=exit_mass,
                               rigorous_escape_upper=F(1, B)+exit_mass))

    returning = []
    for j in (1, 2, 20, 10**6):
        m = 16*j + 3
        row = replay(m, "1100")
        require(all(x > m for x in row["states"][1:-1]), "no earlier return")
        require(row["states"][-1] < m, "return below starting height")
        require(row["normalized_survival"] == F(9*m, 9*m+5)**2,
                "vanishing return loss formula")
        returning.append(dict(B=m, **row))
    amplifying = []
    for j in (1, 2, 20, 10**6):
        m = 8*j + 3
        B = (4*m)//3
        row = replay(m, "110")
        require(row["states"][0] <= B and row["states"][-1] <= B,
                "inside boundary ports")
        require(all(x > B for x in row["states"][1:-1]), "first return ports")
        require(row["clock"] == F(9, 8), "raw return amplification")
        amplifying.append(dict(B=B, **row))

    odd_family = []
    for k in (2, 4, 10, 32, 64):
        m = 2**k - 1
        row = replay(m, "1"*k)
        require(row["states"][-1] == 3**k-1, "all-odd endpoint")
        B = 3**k-2
        mass, trace = first_exit(m, B, 3)
        require(trace["length"] == k, "first exit at last odd step")
        require(mass == (F(1)-F(1,2**k))**2 / (F(1)-F(1,3**k))**2,
                "explicit source survival")
        odd_family.append(dict(k=k, B=B, **row))

    n27 = []
    for B in (27, 32, 64, 256, 1024, 2048, 4096, 4615, 4616):
        mass, trace = first_exit(27, B, 3)
        n27.append(dict(B=B, mass=mass, trace=trace))
    require(n27[-1]["mass"] == 0 and n27[-2]["mass"] > 0,
            "27 boundary closes exactly at peak 4616")

    rounding = []
    for p in (3, 5):
        for t in (1, 3, 8):
            for B in (31, 256):
                weighted_count, error = F(0), F(0)
                for bits in product("01", repeat=t):
                    w, count, delta = word_count(B, "".join(bits), p)
                    weighted_count += w*count
                    error += w*delta
                main_term = B * F(1+p, 4)**t
                require(weighted_count == main_term+error,
                        "exact full-conductor Haar-plus-rounding identity")
                require(abs(error) <= F(1+p*p, 4)**t,
                        "absolute error sum")
                rounding.append(dict(p=p, t=t, B=B, weighted_count=weighted_count,
                                     main_term=main_term, signed_error=error))

    output = dict(finite=finite, returning=returning, amplifying=amplifying,
                  odd_family=odd_family, original_27=n27, rounding=rounding)
    (HERE / "output/finite_checks.json").write_text(json.dumps(output, default=str, indent=2)+"\n")
    print("PASS exact boundary resolvent and signed balance: p=3,5; B=16,31,64,127.")
    print("PASS first-exit mass certificates, return-loss and raw-clock counterfamilies.")
    print("PASS complete source guards, all-odd scale family, and original 27 peak boundary.")
    print("PASS dyadic terminal formula and full-conductor signed rounding identity.")
    for row in finite:
        print("escape upper", row["p"], row["B"], float(row["rigorous_escape_upper"]))
    for row in n27:
        print("27 boundary", row["B"], float(row["mass"]), row["trace"])

    checker.check("all declared exact finite obligations", True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
