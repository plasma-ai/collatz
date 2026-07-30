#!/usr/bin/env python3
"""Exact evidence for the cofinal-clearance inventory fence.

The output directory is a positional argument and defaults beside this file.
All decisions use integers.  The schedules are max-plus anchor grammars, not
asserted positive-orbit realizations.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def require(ok: bool, tag: str, detail: str = "") -> None:
    if not ok:
        raise AssertionError(f"{tag}: {detail}")


def periodic_clearances(ds: tuple[int, ...],
                        gs: tuple[int, ...]) -> tuple[int, ...]:
    require(len(ds) == len(gs) and min(ds) >= 1 and min(gs) >= 1,
            "period-domain")
    m = len(ds)
    out = []
    for i in range(m):
        distance = gs[i]
        values = [0]
        for t in range(1, m + 1):
            k = (i + t) % m
            values.append(3 * ds[k] - 2 * distance)
            if t < m:
                distance += ds[k] + gs[k]
        out.append(max(values))
    return tuple(out)


def attach_positions(rows: list[dict]) -> None:
    p = 0
    for row in rows:
        row["p"] = p
        row["e"] = p + row["d"]
        row["S"] = 3 * row["d"] - 2 * p
        p += row["d"] + row["g"]


def future_clearance(rows: list[dict], i: int) -> int:
    e = rows[i]["e"]
    return max([0] + [
        3 * rows[k]["d"] - 2 * (rows[k]["p"] - e)
        for k in range(i + 1, len(rows))
    ])


def is_pd(rows: list[dict], i: int) -> bool:
    return all(rows[i]["S"] >= rows[k]["S"]
               for k in range(i + 1, len(rows)))


def build_family_p(params: list[tuple[int, int]], h0: int = 2
                   ) -> tuple[list[dict], list[dict]]:
    rows: list[dict] = []
    macros: list[dict] = []
    H = h0
    for n, (K, G) in enumerate(params):
        require(K >= 1 and G >= 1, "P-parameters")
        selected_index = len(rows)
        rows.append({"d": H, "g": G, "kind": "selected", "macro": n})
        for t in range(1, K + 1):
            rows.append({"d": 2, "g": 1, "kind": "filler",
                         "macro": n, "t": t})
        L = G + 3 * K
        Hnext = (2 * L + 4) // 3
        q = 3 * Hnext - 2 * L
        require(q in (2, 3, 4), "P-q", f"n={n} q={q}")
        macros.append({"n": n, "K": K, "G": G, "H": H,
                       "Hnext": Hnext, "q": q,
                       "selected_index": selected_index})
        H = Hnext
    rows.append({"d": H, "g": 1, "kind": "terminal-selected",
                 "macro": len(params)})
    attach_positions(rows)
    return rows, macros


def check_family_p(params: list[tuple[int, int]]) -> dict:
    rows, macros = build_family_p(params)
    total_mass = 0
    selected = []
    for macro in macros:
        i = macro["selected_index"]
        K, G, q = macro["K"], macro["G"], macro["q"]
        expected_selected = max(0, 6 - 2 * G, q)
        require(future_clearance(rows, i) == expected_selected,
                "P-selected-Q", f"n={macro['n']}")
        require(expected_selected <= 4 and is_pd(rows, i),
                "P-selected-pd", f"n={macro['n']}")
        selected.append(i)
        mass = 0
        for t in range(1, K + 1):
            j = i + t
            expected = 2 * G + 6 * t + q - 2
            require(future_clearance(rows, j) == expected,
                    "P-filler-Q", f"n={macro['n']} t={t}")
            mass += expected
        closed = K * (2 * G + q - 2) + 3 * K * (K + 1)
        require(mass == closed, "P-mass", f"n={macro['n']}")
        total_mass += mass
        # Exact macro multiplier lower bound:
        Dinc = macro["H"] + 2 * K
        Einc = G + K
        if G == 1 and macro["H"] >= 2:
            require(3**Dinc * 8 ** (K + 1)
                    >= 2 ** (Dinc + Einc) * 9 ** (K + 1),
                    "P-carry-multiplier", f"n={macro['n']}")
    return {
        "anchors": len(rows),
        "selected": len(selected),
        "selected_density": [len(selected), len(rows)],
        "skipped_mass": total_mass,
        "last_K": macros[-1]["K"],
        "last_Q": future_clearance(rows, macros[-1]["selected_index"] + macros[-1]["K"]),
    }


def build_family_z(params: list[tuple[int, int]], h0: int = 2
                   ) -> tuple[list[dict], list[dict]]:
    rows: list[dict] = []
    macros: list[dict] = []
    H = h0
    for n, (K, G) in enumerate(params):
        require(K >= 1 and G >= 2, "Z-parameters")
        selected_index = len(rows)
        rows.append({"d": H, "g": G, "kind": "selected", "macro": n})
        rows.append({"d": 1, "g": 1, "kind": "depth1", "macro": n})
        for t in range(1, K + 1):
            rows.append({"d": 2, "g": 1, "kind": "filler",
                         "macro": n, "t": t})
        L = G + 2 + 3 * K
        Hnext = (2 * L) // 3
        q = 3 * Hnext - 2 * L
        require(q in (-2, -1, 0), "Z-q", f"n={n} q={q}")
        macros.append({"n": n, "K": K, "G": G, "H": H,
                       "Hnext": Hnext, "q": q,
                       "selected_index": selected_index})
        H = Hnext
    rows.append({"d": H, "g": 1, "kind": "terminal-selected",
                 "macro": len(params)})
    attach_positions(rows)
    return rows, macros


def check_family_z(params: list[tuple[int, int]]) -> dict:
    rows, macros = build_family_z(params)
    total_mass = 0
    for macro in macros:
        i = macro["selected_index"]
        K, G, q = macro["K"], macro["G"], macro["q"]
        require(future_clearance(rows, i) == 0 and is_pd(rows, i),
                "Z-selected", f"n={macro['n']}")
        first = q + 2 * G + 2
        require(future_clearance(rows, i + 1) == first,
                "Z-depth1-Q", f"n={macro['n']}")
        mass = first
        for t in range(1, K + 1):
            j = i + 1 + t
            expected = q + 2 * G + 6 * t + 2
            require(future_clearance(rows, j) == expected,
                    "Z-filler-Q", f"n={macro['n']} t={t}")
            mass += expected
        closed = (K + 1) * (q + 2 * G + 2) + 3 * K * (K + 1)
        require(mass == closed, "Z-mass", f"n={macro['n']}")
        total_mass += mass
    return {
        "anchors": len(rows),
        "selected": len(macros),
        "selected_density": [len(macros), len(rows)],
        "skipped_mass": total_mass,
        "last_K": macros[-1]["K"],
    }


def steer_slope(turns: int = 8) -> list[dict]:
    """Alternately force R above +t and below -t by exact comparisons."""
    H = 2
    D = E = 0
    out = []
    for t in range(1, turns + 1):
        want_high = t % 2 == 1
        if want_high:
            G, K = 1, 1
            while True:
                Dn, En = D + H + 2 * K, E + G + K
                if 3**Dn > 2 ** (Dn + En + t):
                    break
                K *= 2
        else:
            K, G = 1, 2
            while True:
                Dn, En = D + H + 2 * K, E + G + K
                if 3**Dn * 2**t < 2 ** (Dn + En):
                    break
                G *= 2
        L = G + 3 * K
        Hnext = (2 * L + 4) // 3
        q = 3 * Hnext - 2 * L
        require(q in (2, 3, 4), "steer-q")
        D, E = Dn, En
        if want_high:
            require(3**D > 2 ** (D + E + t), "steer-high")
        else:
            require(3**D * 2**t < 2 ** (D + E), "steer-low")
        out.append({"turn": t, "side": "high" if want_high else "low",
                    "K": K, "G": G, "H": H, "Hnext": Hnext,
                    "D": D, "E": E})
        H = Hnext
    return out


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def seed63_shadow() -> dict:
    xs = [63]
    hits = 0
    while len(xs) < 500:
        xs.append(T(xs[-1]))
        if xs[-1] == 1:
            hits += 1
            if hits == 2:
                break
    a = [v2(x + 1) for x in xs]
    anc = [i for i in range(len(xs))
           if a[i] >= 1 and (i == 0 or a[i - 1] == 0)]
    require(0 in anc and 16 in anc and a[0] == 6, "seed63-anchors")
    e = a[0]
    Q = max(3 * a[e + h] - 2 * h for h in range(len(a) - e))
    O = sum(xs[t] & 1 for t in range(16))
    E = 16 - O
    require(Q == 0 and O == 11 and E == 5, "seed63-counts")
    require(3**O > 2**16 and 2 * E < 3 * (O - a[0]),
            "seed63-counterwindow")
    return {"anchors": [0, 16], "depth": 6, "Q": Q, "O": O, "E": E}


def parse_args() -> argparse.Namespace:
    default = Path(__file__).resolve().with_name("output")
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path, default=default)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    v1_d, v1_g = (9, 2, 2, 2, 2), (1, 1, 1, 1, 1)
    v0_d, v0_g = (9, 1, 2, 2, 2, 2), (2, 1, 1, 1, 1, 1)
    v1_q = periodic_clearances(v1_d, v1_g)
    v0_q = periodic_clearances(v0_d, v0_g)
    require(v1_q == (4, 7, 13, 19, 25), "periodic-V1-Q")
    require(v0_q == (0, 4, 7, 13, 19, 25), "periodic-V0-Q")
    require(3**17 > 2**22 and 2**40 > 3**18, "periodic-V1-certs")
    require(3**18 > 2**25 and 2 * 7 < 3 * (18 - 9),
            "periodic-V0-certs")
    print("PASS periodic predecessors "
          "V1 Q=(4,7,13,19,25), V0 Q=(0,4,7,13,19,25)")

    P = check_family_p([(n + 1, 1) for n in range(80)])
    print("PASS Family P macros=80 selected_Q<=4, every filler formula exact, "
          f"density={P['selected']}/{P['anchors']}, "
          f"skipped_mass={P['skipped_mass']}, last_Q={P['last_Q']}")

    P_mixed = check_family_p([
        (1 + (7 * n) % 19, 1 + (11 * n) % 23)
        for n in range(73)
    ])
    print("PASS Family P mixed macros=73 both K,G varied, "
          "every selected/filler formula exact, "
          f"skipped_mass={P_mixed['skipped_mass']}")

    Z = check_family_z([(n + 1, 2 + (n % 5)) for n in range(60)])
    print("PASS Family Z macros=60 selected_Q=0, every filler formula exact, "
          f"density={Z['selected']}/{Z['anchors']}, "
          f"skipped_mass={Z['skipped_mass']}")

    steering = steer_slope()
    print("PASS slope steering exact alternation "
          + ",".join(f"{x['side']}{x['turn']}" for x in steering))

    s63 = seed63_shadow()
    print("PASS seed-63 genuine finite shadow anchors=(0,16) d=6 Q=0 "
          "O=11 E=5")

    payload = {
        "periodic": {"V1_Q": list(v1_q), "V0_Q": list(v0_q)},
        "family_P": P,
        "family_P_mixed": P_mixed,
        "family_Z": Z,
        "steering": steering,
        "seed63": s63,
        "scope": "max-plus grammar; no infinite positive-orbit realization asserted",
    }
    destination = args.output / "summary.json"
    destination.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(f"PASS wrote {destination}")
    print("OVERALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
