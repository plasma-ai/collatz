"""Replay exact packet-envelope evidence, with no cached mathematical inputs.

Run: uv run --no-sync python
wiki/research/spine_potential/late_source_green/packet_envelope/evidence/main.py
(the command is one line). Checks: certified backward windows, ownership,
short-comparator witnesses, finite boundary identities, complete defect flights,
and 46 complete future controls. Integer, rational and Q(sqrt(6)) comparisons
decide every obligation; floating output is diagnostic only. Dependencies are
the standard library and tools.Checker. Runtime is a few minutes, single-threaded,
under 2 GiB. All generated comparator inputs are rebuilt in output/ on each run.
No finite panel proves the open all-source PACKET or AMP bound.
"""

from contextlib import redirect_stdout
from fractions import Fraction
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))

import backward  # noqa: E402
import consumers  # noqa: E402
import defects  # noqa: E402
import flights  # noqa: E402
import gains  # noqa: E402
import ownership  # noqa: E402
import packets  # noqa: E402
from support import OUTPUT  # noqa: E402


def require(ok, detail):
    if not ok:
        raise AssertionError(detail)


def read_output(name):
    return json.loads((OUTPUT / name).read_text())


def windows(params):
    for key, wide in (("short_window", False), ("wide_window", True)):
        y, n = params[key]
        ownership.run(y, n, OUTPUT / (key + ".json"), wide)
        data = read_output(key + ".json")
        actual = [[r["owner"], r["end"], r["time"], r["odd"], r["renewals"],
                   r["new"]["owner"], r["new"]["time"]] for r in data["endings"]]
        require(actual == params["owner_endings"], "all five exact ownership endpoints")
        require(all(r["entire_segment_certified"] and r["endpoint_certified"]
                    for r in data["endings"]), "infinite-source exclusion on full owned segments")
    short = read_output("short_window.json")
    p433 = next(r for r in short["rows"] if r["y"] == 433)
    require((p433["maximum"]["owner"], p433["maximum"]["time"],
             p433["fresh"]["owner"], p433["fresh"]["time"]) == (31, 47, 433, 0),
            "endpoint 433 comparators")
    wide = read_output("wide_window.json")
    require(len(wide["defects"]) == 11, "eleven internal defects below 8192")
    require(sum(r["y"] < 4096 and r["strict"] for r in wide["rows"]) == 81,
            "81 strict K/F failures below 4096")
    require(sum(max(r["x"], r["y"]) < 4096 for r in wide["defects"]) == 9,
            "nine internal defects below 4096")
    require(wide["band_16_32_survivors"] ==
            [dict(renewals=j, sources=[31] if j < 8 else []) for j in range(3, 9)],
            "complete-band single-owner plateau through seven renewals")


def short_family(params):
    for j in params["all_odd_exponents"]:
        p, nodes, prunes = backward.solve(3**j - 1, j - 1)
        require(p[3:] == (3*2**j - 2, j, j - 1), "exact short-comparator maximizer")
        q = backward.value(3*2**j - 2, j, j - 1)
        require(ownership.sign(p[0]*q[2] - q[0]*p[2],
                               p[1]*q[2] - q[1]*p[2]) == 0, "exact formula value")
        print(json.dumps(dict(exponent=j, visited=nodes, pruned=prunes)))


def finite_packets():
    defects.run()
    packets.run()
    data = read_output("packets.json")
    require(data["positive_overpayment_count"] == 41, "41 strict positive-part overpayments")
    require(data["maximal_normalized_positive_charge"]["y"] == 4616,
            "largest finite positive charge at 4616")
    edges = {tuple(r["edge"]): r for r in data["defect_sources"]}
    require((edges[(395, 593)]["source"], edges[(395, 593)]["next_owner"]) == (31, 103),
            "increasing retirement-source label")
    require((edges[(572, 286)]["source"], edges[(572, 286)]["next_owner"]) == (751, 381),
            "decreasing retirement-source label")
    chains = {(r["start"], r.get("end")): r for r in data["chains"]}
    require(chains[(286, 593)]["expands"] and chains[(593, 1154)]["expands"],
            "two consecutive expanding defect flights")


def complete_flights(params):
    flights.run(params["flight_sources"], params["inverse_node_ceiling"], OUTPUT / "flights.json")
    rows = read_output("flights.json")
    require([len(r["defects"]) for r in rows] == [4, 2, 3], "complete defect counts")
    r = next(r for r in rows if r["source"] == 703)
    require([d["edge"] for d in r["defects"]] == params["three_flight_edges"],
            "all four consecutive defect edges on 703")
    b = next(b for b in r["blocks"] if b["width"] == 3)
    require((b["start"], b["end"], b["steps"]) == (9148, 9406, 38),
            "three-flight endpoints and time")
    require(Fraction(b["coefficient"]) == Fraction(3**24, 2**38), "24 odd steps")
    require(b["expands"] and 3**120*9149**4 > 2**190*9407**4,
            "strict three-flight expansion")


def complete_gains():
    gains.run()
    data = read_output("gains.json")
    require(len(data["rows"]) == 46, "all 46 full-future controls")
    require(data["constant_one_failures"] == [27, 31], "scope of auxiliary exponent failures")
    require(all(r["packet_gain_constant_one_pass"] for r in data["rows"]),
            "AMP-shaped constant-one bound on declared controls only")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    params = json.loads((HERE / "assets" / "parameters.json").read_text())
    OUTPUT.mkdir(exist_ok=True)
    checker = Checker()
    checks = [
        ("complete backward windows and ownership", lambda: windows(params)),
        ("short-comparator infinite-family sample", lambda: short_family(params)),
        ("carry consumer, constants and native controls", consumers.run),
        ("finite signed boundaries and first-defect identity", finite_packets),
        ("complete defect flights and three-flight refutation", lambda: complete_flights(params)),
        ("full-future packet amplification controls", complete_gains),
    ]
    for i, (name, fn) in enumerate(checks):
        try:
            with (OUTPUT / f"check_{i}.txt").open("w") as log, redirect_stdout(log):
                fn()
        except Exception as exc:
            checker.check(name, False, f"{type(exc).__name__}: {exc}")
            break  # A dependent check may never consume stale products.
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
