"""Targeted exact tests of the proposed two-source completion charge.

Reads retained control inputs and writes only disposable output. A passing
finite check is not an infinite ordinary realization or an exit supplier.
"""

import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker

CHECKER = Checker(quiet=True)
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
OUTPUT = Path(__file__).resolve().parents[1] / "output"
OWNER = ROOT / (
    "wiki/research/spine_potential/g2_prime_top_density_kill_l528/"
    "bounded_depth_returns/integer_orbit_operations"
)
SPEC = importlib.util.spec_from_file_location(
    "pole_exact", OWNER / "pole_excursions/evidence/main.py"
)
POLE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(POLE)


def need(value, message):
    if not CHECKER.check(message, bool(value)):
        raise ValueError(message)


def trajectory(n):
    values, odd_counts = [], []
    seen = set()
    x, odd = n, 0
    for _ in range(100000):
        if x in seen:
            break
        seen.add(x)
        values.append(x)
        odd_counts.append(odd)
        odd += x & 1
        x = POLE.step(x)
    else:
        raise ValueError("test trajectory did not close within its scope")
    need((x, values[-1]) in ((1, 2), (2, 1)), "unexpected cycle in finite control")
    depths = [POLE.depth(x) for x in values]
    envelopes = [0] * len(values)
    future = 3 if x == 1 else 1
    for i in range(len(values) - 1, -1, -1):
        future = max(3 * depths[i], future - 2)
        envelopes[i] = future
    return values, odd_counts, depths, envelopes


def closed_charge(r, cover):
    row = POLE.closed_loop(r, cover)
    u, v, ramp = row["input"], row["output"], row["ramp"]
    guard = (2 * len(u)) // 3
    bits = "1" * ramp + u + "1" * guard + "0"
    n = POLE.residue(bits) + 37 * (1 << len(bits))
    m = (17 * n - 15) // 32
    need(32 * m == 17 * n - 15, "original pole source")
    x, y, px, py = n, m, F(1), F(1)
    a = F(17, 32)
    signed, variation = F(0), F(0)
    first_F = None
    for t, (e, f) in enumerate(zip("1" * ramp + u, "1" * ramp + v)):
        need(str(x & 1) == e and str(y & 1) == f, "literal paired words")
        delta = F(y + 1) - a * py / px * (x + 1)
        value = F(y + 1) / py - a * F(x + 1) / px
        need(value == delta / py, "original completion-gap identity")
        if t == ramp:
            need(value == 0, "entrance pole completion")
            first_F = value
        toll = (1 - int(f)) / py - a * (1 - int(e)) / px
        if t >= ramp:
            signed += toll
            variation += abs(toll)
        old_F = value
        x, y = POLE.step(x), POLE.step(y)
        px *= F(3 if e == "1" else 1, 2)
        py *= F(3 if f == "1" else 1, 2)
        need(F(y + 1) / py - a * F(x + 1) / px == old_F + toll,
             "literal completion-charge increment")
    need(first_F == 0 and signed == 0 and variation > 0, "closed signed cancellation")
    need(px == py and F(y + 1) == a * (x + 1), "closed pole return")
    vals, odds, depths, env = trajectory(n)
    need(env[ramp] == 15 and depths[ramp] == 5, "L4561 full input guard")
    yvals, yodds, ydepths, yenv = trajectory(m)
    eligible = [t for t in range(ramp, ramp + len(u) + 1)
                if env[t] == 3 * depths[t] and depths[t] <= 5]
    need(eligible and all(t - ramp <= 2 and yenv[t] >= 18 * r - 3 for t in eligible),
         "L4561 exact selector obstruction")
    exit_at = next(i for i in range(ramp, len(yenv)) if yenv[i] <= 15)
    return dict(r=r, source=str(n), companion=str(m), ramp=ramp,
                length=len(u), guard=guard, input_D=env[ramp],
                output_D=yenv[ramp], first_D15_exit_offset=exit_at-ramp,
                signed_charge=str(signed), total_variation=str(variation),
                variation_over_source=str(variation / (n + 1)))


def roundtrip_charge(row):
    r, e = row["r"], row["e"]
    u, m = int(row["root"]), int(row["source"])
    ell = r + e + 5
    lam = 2**(e + 1) * F(2, 3)**(r + 4)
    defect = 2**e * (1 + F(2, 3)**r) - 1
    values, odds, depths, env = trajectory(m)
    need(values[ell] == u and all(D > 15 for D in env[:ell + 1]),
         "L4565 entire forward no-exit interval")
    need(env[ell] == 18 and env[ell + 1] == 15,
         "L4565 exact first threshold exit")
    for t in range(ell + 2):
        p = F(3**odds[t], 2**t)
        need(F(values[t] + 1) / p <= lam * (u + 1), "whole original budget")
    need(F(values[ell] + 1, 1) / F(3**odds[ell], 2**ell) - (m + 1) == defect,
         "exact total completion tax")
    need(lam <= F(9, 10) and 0 < m < u, "strict source payment")
    return dict(r=r, e=e, source=str(m), input_source=str(u),
                first_D15_exit=ell+1, full_D_source=env[0],
                complete_tax=str(defect), relative_tax=str(defect/(u+1)),
                normalized_price=str(lam))


def control_residual(q, c):
    # The proposed ternary shifted-coordinate formula on one common odd pair.
    x, y, a = 3, 1, F(1, 2)
    delta = y + 1 - a * (x + 1)
    xx, yy = (q * x + c) / F(2), (q * y + c) / F(2)
    actual = yy + 1 - a * (xx + 1)
    return str(actual - q * delta / 2)


def shadow_block_checks():
    """Check the local 011/111 bridge; no unproved original entry is used."""
    rows = []
    h = 2
    for requested in (16, 32, 64, 128):
        multiplier = 3**(12 + 3*h)
        modulus = 1 << (requested + 1)
        u = -pow(multiplier, -1, modulus) % modulus
        if (multiplier*u + 1) % (2*modulus) == 0:
            u += modulus
        need(u > 0 and u & 1, "ordinary phase parameter")
        x0, y0 = 206 * 2**(3*h)*u - 10, 3**12 * 2**(3*h)*u - 1
        x, y, px, py = x0, y0, F(1), F(1)
        a = F(3**12, 206)
        for j in range(h):
            need(F(y + 1, 1)/py == a*(F(x + 1, 1)/px + 9/px),
                 "local constant completion across the shadow")
            for eb, fb in zip("011", "111"):
                need(str(x & 1) == eb and str(y & 1) == fb,
                     "local paired shadow word is literal")
                x, y = POLE.step(x), POLE.step(y)
                px *= F(3 if eb == "1" else 1, 2)
                py *= F(3, 2)
        need(y % 2 == 0 and POLE.depth(POLE.step(y)) == requested,
             "first departure gives the prescribed second burst")
        _, _, _, dx = trajectory(x)
        _, _, _, dy = trajectory(y)
        need(dy[0] >= 3*requested - 2, "current depth zero is not full depth")
        rows.append(dict(h=h, next_burst=requested, parameter=str(u),
                         local_input=str(x0), local_output=str(y0),
                         terminal_input=str(x), terminal_output=str(y),
                         terminal_input_D=dx[0], terminal_output_D=dy[0],
                         output_current_depth=POLE.depth(y),
                         scope="Local ordinary pair only; original source-entry payment is not imported."))
    return rows


def main():
    cover = json.loads((OWNER / "pole_excursions/evidence/assets/carry_cover.json").read_text())
    poles = [closed_charge(r, cover) for r in (2, 6, 13, 54)]
    assets = OWNER / (
        "excursion_transport/companions/completion_budget/staggered_exits/"
        "evidence/assets/price_roots.json"
    )
    prices = [roundtrip_charge(row) for row in json.loads(assets.read_text())]
    shadows = shadow_block_checks()
    controls = {"3x+1": control_residual(3, 1),
                "3x-1": control_residual(3, -1),
                "5x+1": control_residual(5, 1)}
    need(controls == {"3x+1": "0", "3x-1": "-1/2", "5x+1": "-1/2"},
         "unchanged pole formula control discrimination")
    result = {"closed_poles": poles, "roundtrips": prices, "shadow_blocks": shadows, "controls": controls,
              "scope": "Finite ordinary convergent controls; no fixed source across parameters."}
    (OUTPUT / "paired_charge_checks.json").write_text(json.dumps(result, indent=2) + "\n")
    for row in poles:
        print(json.dumps({k: row[k] for k in ("r", "input_D", "output_D", "first_D15_exit_offset", "signed_charge")}))
    for row in prices:
        print(json.dumps({k: row[k] for k in ("r", "first_D15_exit", "full_D_source", "relative_tax")}))
    for row in shadows:
        print(json.dumps({k: row[k] for k in ("next_burst", "terminal_input_D", "terminal_output_D", "output_current_depth")}))
    print(json.dumps(controls))


if __name__ == "__main__":
    main()
