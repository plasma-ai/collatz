"""Translate selected source duals into exact inhomogeneous jet price bounds."""

import json
from fractions import Fraction as Q
from pathlib import Path

from . import arithmetic as ft
from .arithmetic import CHECK

HERE = Path(__file__).resolve().parents[1] / "assets"


def require(value, message):
    if not CHECK.check(message, bool(value)):
        raise RuntimeError(message)


def main():
    base = json.loads((HERE / "four_block.json").read_text())
    repair = json.loads((HERE / "repairs.json").read_text())
    old = base["seeds"][1]
    R = [[0] * 13 + p for p in old["form"]]
    output = []
    for s in (10, 13):
        dual = json.loads((HERE / f"dual_four_block_{s}.json").read_text())
        seed = repair["fixed_class_shorter_surplus"] if s == 10 else base["seeds"][2]
        cor = repair["correction"] if s == 10 else base["corrections"][1]
        delta = list(map(Q, dual["dual"]))
        cols = dual["columns"]
        inner = lambda A, delta=delta, cols=cols: sum(
            dd * A[j][a] * ft.RHO**a for dd, (j, a) in zip(delta, cols)
        )
        theta = Q(dual["phase"], dual["prime"]) - inner(R)
        rem = theta - theta.numerator // theta.denominator
        distance = min(rem, 1 - rem)
        lower = distance / Q(dual["dual_inf"])
        correction = cor["form"]
        require(
            correction
            == [[x - y for x, y in zip(p, q)] for p, q in zip(seed["form"], R)],
            "whole correction",
        )
        require(
            (inner(seed["form"]) - Q(dual["phase"], dual["prime"])).denominator == 1,
            "seed target phase",
        )
        require((inner(correction) - theta).denominator == 1, "translated affine phase")
        require(
            lower <= ft.wnorm(correction) == Q(cor["norm"]), "full correction sandwich"
        )
        fs = {1: base["c"], 2: ft.conv(base["c"], base["c"], len(base["c"]))}
        jets = ft.contact_series(correction, fs, 110 + s)
        oldjets = ft.contact_series(R, fs, 110 + s)
        require(
            not any(jets[:110])
            and all(x + y == 0 for x, y in zip(jets[110:], oldjets[110:])),
            "every fresh jet is included",
        )
        row = {
            "m": 56,
            "surplus": s,
            "prime": dual["prime"],
            "lambda_": dual["lambda_"],
            "old_shifted": R,
            "correction": correction,
            "theta": str(theta),
            "phase_distance": str(distance),
            "dual_inf": dual["dual_inf"],
            "lower": str(lower),
            "upper": cor["norm"],
            "log2_lower": ft.lg(lower),
            "log2_upper": ft.lg(Q(cor["norm"])),
            "triangle_lower": str(max(Q(0), Q(dual["lower"]) - ft.wnorm(R))),
        }
        output.append(row)
        print(
            json.dumps(
                {
                    k: row[k]
                    for k in ("m", "surplus", "lambda_", "log2_lower", "log2_upper")
                }
            ),
            flush=True,
        )
    require(len(output) == 2, "both correction domains")
    print("BOTH FULL AFFINE JET CORRECTION LOWER BOUNDS PASS", flush=True)


if __name__ == "__main__":
    main()
