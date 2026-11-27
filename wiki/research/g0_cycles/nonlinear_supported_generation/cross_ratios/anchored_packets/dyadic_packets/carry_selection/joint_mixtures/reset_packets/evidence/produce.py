"""Replay exact finite research domains; outputs are disposable, never premises.

Use --probe all (default), or select norms, full_class, dictionary, averages,
crossing, or packet_minima. Run from the repository root with the installed
project environment. All input ranges are those in arithmetic_limits.md and
reset_constructions.md; no unbounded conclusion follows from these searches.
"""
import argparse
import contextlib
import importlib
import json
from pathlib import Path
import sys
from tools import Checker


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    names = ("norms", "full_class", "dictionary", "averages", "crossing", "packet_minima")
    parser.add_argument("--probe", choices=("all",)+names, default="all")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    output = root / "output"
    output.mkdir(exist_ok=True)
    sys.path.insert(0, str(root / "util"))
    check = Checker(quiet=True)
    mapping = {"norms": "prefix_norms", "full_class": "full_class_sieve",
               "dictionary": "anchor_dictionary", "averages": "run_averages",
               "crossing": "crossing_dictionary"}
    for name in names if args.probe == "all" else (args.probe,):
        with (output / (name + "_producer.log")).open("w") as log:
            with contextlib.redirect_stdout(log):
                if name == "packet_minima":
                    from reset_solver import search
                    panels = (
                        ("native499", "1111312123", "1131113212", 499, (9, 1, 1)),
                        ("native5", "11113111122412122", "11111211212321115", 5, (13, 11, 11)),
                    )
                    results = {}
                    for label, w, v, k, expected in panels:
                        w, v = tuple(map(int, w)), tuple(map(int, v))
                        minima = []
                        for mode, first in zip(("Z16", "Rtarget", "positive"), expected):
                            at = search(w, v, k, first, accept_all=True)
                            below = search(w, v, k, first-1, accept_all=True)
                            check.check(label + " " + mode + " minimum",
                                        at[mode] is not None and below[mode] is None)
                            minima.append(dict(mode=mode, minimum=first, witness=at[mode]))
                        results[label] = minima
                    (output / "packet_minima.json").write_text(json.dumps(results, indent=2))
                else:
                    module = importlib.import_module(mapping[name])
                    module.main(40) if name == "norms" else module.main()
                    data = json.loads((output / (mapping[name] + ".json")).read_text())
                    if name == "norms":
                        check.check("complete norm test domain", data["words"] == 8431
                                    and data["cache_size"] == 1520 and not data["passing"]
                                    and not data["det_mismatch"])
                    check.check(name + " reconstruction", data is not None)
        print(name + " replayed", flush=True)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
