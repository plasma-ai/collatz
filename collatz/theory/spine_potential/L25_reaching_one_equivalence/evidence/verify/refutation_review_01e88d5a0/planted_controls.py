#!/usr/bin/env python3
"""Planted-control attempts against the author harness evidence/main.py.

Loads the frozen main.py as a module (read-only, from the extraction),
monkeypatches one function per control, and reports whether each leg
FAILS as it should. Nothing in the extraction is modified.

Controls
  A  syr under-reduces (divides out 2^{v-1} when v >= 2)  -> check_fusing must fail
  B  odd_part off by one on even n                        -> check_fusing must fail
  C  a false model: the 3n-1 system (5 -> 14 -> 7 -> 20 -> 10 -> 5
     never reaches 1) with C, T, syr all mutated consistently
                                                          -> check_agreement must fail
  D  same false model but reaches_one made dishonest
     (returns True on horizon exhaustion)                  -> check_agreement passes:
     shows that the leg's teeth are exactly the UNKNOWN verdict
  E  micro-claim range widened to i <= v                   -> check_microclaim must fail
     (at n = 1: 4/4 = 1), confirming the i < v boundary is sharp
  F  micro-claim leg with n = 1 excluded and i <= v        -> must still fail (n = 5: 16/16 = 1)

Usage: python3 planted_controls.py /path/to/extraction/evidence/main.py
"""

import importlib.util
import io
import sys
from contextlib import redirect_stdout


def load(path):
    spec = importlib.util.spec_from_file_location("l25_main", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run(fn, *args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        ok = fn(*args)
    return ok, buf.getvalue().strip().splitlines()[-1] if buf.getvalue().strip() else ""


def main():
    path = sys.argv[1]
    bound = 5000
    results = []

    # baseline
    m = load(path)
    ok_f, _ = run(m.check_fusing, bound)
    ok_m, _ = run(m.check_microclaim, bound)
    ok_a, _ = run(m.check_agreement, bound)
    results.append(("baseline (unmodified copy in memory)", ok_f and ok_m and ok_a, "expected PASS"))

    # A: syr under-reduces
    m = load(path)
    orig_v2 = m.v2

    def bad_syr(n):
        mm = 3 * n + 1
        v = orig_v2(mm)
        return (mm >> (v - 1), v - 1) if v >= 2 else (mm >> v, v)
    m.syr = bad_syr
    ok, msg = run(m.check_fusing, bound)
    results.append(("A syr under-reduces -> check_fusing", ok, f"expected FAIL; msg: {msg}"))

    # B: odd_part off by one
    m = load(path)

    def bad_odd(n):
        w = orig_v2(n)
        return n >> (w - 1) if w >= 1 else n
    m.odd_part = bad_odd
    ok, msg = run(m.check_fusing, bound)
    results.append(("B odd_part off by one -> check_fusing", ok, f"expected FAIL; msg: {msg}"))

    # C: false model 3n-1, consistent maps, honest horizon
    m = load(path)
    m.C = lambda n: n // 2 if n % 2 == 0 else 3 * n - 1
    m.T = lambda n: n // 2 if n % 2 == 0 else (3 * n - 1) // 2

    def syr_minus(n):
        mm = 3 * n - 1
        v = orig_v2(mm)
        return mm >> v, v
    m.syr = syr_minus
    ok, msg = run(m.check_agreement, bound, 5000)
    results.append(("C 3n-1 model, honest horizon -> check_agreement", ok, f"expected FAIL; msg: {msg}"))

    # D: same false model, dishonest horizon
    def dishonest(n, step, horizon):
        x = n
        for _ in range(horizon):
            if x == 1:
                return True
            x = step(x)
        return True
    m.reaches_one = dishonest
    ok, msg = run(m.check_agreement, bound, 5000)
    results.append(("D 3n-1 model, dishonest horizon -> check_agreement", ok, f"expected PASS (shows UNKNOWN is the leg's teeth); msg: {msg}"))

    # E: micro-claim range widened to i <= v
    m = load(path)

    def wide_micro(bound):
        for n in range(1, bound + 1, 2):
            mm = 3 * n + 1
            v = orig_v2(mm)
            for i in range(v + 1):
                if mm >> i == 1:
                    print(f"micro-claim(wide): (3n+1)/2^{i} = 1 at odd {n}, i <= v")
                    return False
        return True
    ok, msg = run(wide_micro, bound)
    results.append(("E micro-claim widened to i <= v -> leg", ok, f"expected FAIL; msg: {msg}"))

    # F: widened, n = 1 excluded
    def wide_micro_no1(bound):
        for n in range(3, bound + 1, 2):
            mm = 3 * n + 1
            v = orig_v2(mm)
            for i in range(v + 1):
                if mm >> i == 1:
                    print(f"micro-claim(wide,n!=1): (3n+1)/2^{i} = 1 at odd {n}, i <= v")
                    return False
        return True
    ok, msg = run(wide_micro_no1, bound)
    results.append(("F micro-claim widened, n != 1 -> leg", ok, f"expected FAIL; msg: {msg}"))

    for name, ok, note in results:
        print(f"{'PASS' if ok else 'FAIL':4}  {name}  [{note}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
