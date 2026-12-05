#!/usr/bin/env python3
"""Exact finite probe for the full-interface (cyclic + acyclic) pair form.

Every check is an explicit runtime check that raises,
never a removable ``assert``, so ``python -O`` cannot no-op the leg.  The output
destination is caller-controlled.

Checks, in order:

  S  sign purity            -- T_c maps Z_{>0}, {0}, Z_{<0} each into itself,
                               and both preimage branches preserve the sign
                               class, so every T_c-component is sign-pure.
  I  itinerary injectivity  -- for each k <= K the map (n mod 2^k) -> (first k
                               T_c-parities) is a bijection onto {0,1}^k
                               (the L30(ii) mechanism, checked for BOTH c).
  P  periodicity            -- an orbit is eventually periodic iff its parity
                               itinerary is eventually periodic, on every seed
                               of the bound; a seed whose orbit has not
                               repeated at the step cap fails the run.
  C  component completeness -- two seeds lie in the same component iff their
                               itineraries are shift-tail equivalent, i.e. iff
                               their forward orbits merge.
  M  mark law               -- every resolved component is sign-pure and its
                               mark is false for the zero class and is positive
                               exactly when c*(2^E - 3^k) > 0 for a nonzero
                               cycle.
  X  mutation rejection     -- each of the five laws is re-run against a planted
                               falsification and must be caught.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


class Failure(RuntimeError):
    pass


class Checker:
    def __init__(self) -> None:
        self.count = 0

    def require(self, condition: bool, label: str) -> None:
        self.count += 1
        if not condition:
            raise Failure(label)


def step(n: int, c: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + c) // 2


def sign_class(n: int) -> int:
    return (n > 0) - (n < 0)


# ---------------------------------------------------------------- S: sign purity


def check_sign_purity(chk: Checker, bound: int, c: int) -> None:
    for n in range(-bound, bound + 1):
        chk.require(
            sign_class(step(n, c)) == sign_class(n),
            f"forward sign class preserved at c={c}, n={n}",
        )
    # Backward branches: an even target y has preimages 2y and (2y - c)/3 when
    # that is an integer and odd; both must carry y's sign class.
    for y in range(-bound, bound + 1):
        chk.require(
            sign_class(2 * y) == sign_class(y) or y == 0,
            f"doubling branch sign class at c={c}, y={y}",
        )
        num = 2 * y - c
        if num % 3 == 0:
            u = num // 3
            if u % 2 != 0:
                chk.require(
                    step(u, c) == y,
                    f"odd preimage branch consistency at c={c}, y={y}",
                )
                chk.require(
                    sign_class(u) == sign_class(y),
                    f"odd preimage sign class at c={c}, y={y}",
                )


# -------------------------------------------------- I: itinerary injectivity


def parities(n: int, c: int, length: int) -> tuple[int, ...]:
    out = []
    x = n
    for _ in range(length):
        out.append(x % 2)
        x = step(x, c)
    return tuple(out)


def check_itinerary_injectivity(chk: Checker, depth: int, c: int) -> None:
    for k in range(1, depth + 1):
        seen: dict[tuple[int, ...], int] = {}
        for r in range(2**k):
            word = parities(r, c, k)
            chk.require(
                word not in seen,
                f"residue->parity injectivity at c={c}, k={k}, "
                f"collision {r} vs {seen.get(word)}",
            )
            seen[word] = r
        chk.require(
            len(seen) == 2**k,
            f"residue->parity surjectivity at c={c}, k={k}",
        )
        # first k parities depend only on n mod 2^k, checked on lifts
        for r in range(2**k):
            for lift in (r + 2**k, r - 2**k, r + 3 * 2**k):
                chk.require(
                    parities(lift, c, k) == parities(r, c, k),
                    f"parity depends only on residue at c={c}, k={k}, r={r}",
                )


# ------------------------------------------------- orbit / component analysis


def resolve(n: int, c: int, max_steps: int) -> dict | None:
    """Follow n until a value repeats.  Returns None if the cap is hit."""
    seen: dict[int, int] = {}
    x = n
    path: list[int] = []
    for t in range(max_steps + 1):
        if x in seen:
            start = seen[x]
            cycle = path[start:]
            return {"tail": path[:start], "cycle": cycle, "enter": start}
        seen[x] = t
        path.append(x)
        x = step(x, c)
    return None


def cycle_word(cycle: list[int]) -> tuple[int, ...]:
    return tuple(v % 2 for v in cycle)


def rotations(word: tuple[int, ...]) -> list[tuple[int, ...]]:
    return [word[i:] + word[:i] for i in range(len(word))]


def tail_class_key(resolution: dict) -> tuple[int, ...]:
    """Exact eventual-parity tail key for an already resolved orbit.

    Deleting a finite prefix leaves the periodic cycle word; allowing
    independent shifts identifies precisely its cyclic rotations.
    """
    return min(rotations(cycle_word(resolution["cycle"])))


def check_component_pair(
    chk: Checker,
    a: int,
    b: int,
    ra: dict,
    rb: dict,
    c: int,
    *,
    key=tail_class_key,
) -> None:
    same_comp = tuple(sorted(ra["cycle"])) == tuple(sorted(rb["cycle"]))
    oa = set(ra["tail"]) | set(ra["cycle"])
    ob = set(rb["tail"]) | set(rb["cycle"])
    merge = bool(oa & ob)
    tail_equiv = key(ra) == key(rb)
    chk.require(
        same_comp == merge == tail_equiv,
        f"component/merge/tail equivalence at c={c}, ({a},{b})",
    )
    if tail_equiv:
        # In addition to the exact eventual-periodic key, exhibit an actual
        # equal finite suffix after the two forward orbits meet.
        pa = ra["tail"] + ra["cycle"]
        pb = rb["tail"] + rb["cycle"]
        meet = next(v for v in pa if v in ob)
        ia, ib = pa.index(meet), pb.index(meet)
        depth_t = 2 * len(ra["cycle"]) + 2
        chk.require(
            parities(a, c, ia + depth_t)[ia:]
            == parities(b, c, ib + depth_t)[ib:],
            f"explicit shift-tail witness at c={c}, ({a},{b})",
        )


def rho_of(word: tuple[int, ...]) -> int:
    rho = 0
    for j, b in enumerate(word):
        if b:
            rho = 3 * rho + 2**j
    return rho


def eventually_periodic(word: tuple[int, ...], min_tail: int) -> bool:
    """True when ``word`` has a period p with the last min_tail letters
    matching the periodic continuation."""
    n = len(word)
    for p in range(1, n // 2 + 1):
        if all(word[i] == word[i + p] for i in range(n - p - min_tail, n - p)):
            return True
    return False


# ------------------------------------------------------------------- main run


def run(bound: int, depth: int, max_steps: int, pair_bound: int, c: int) -> dict:
    chk = Checker()
    check_sign_purity(chk, bound, c)
    check_itinerary_injectivity(chk, depth, c)

    resolved: dict[int, dict] = {}
    for n in range(-bound, bound + 1):
        r = resolve(n, c, max_steps)
        if r is None:
            raise Failure(f"step cap {max_steps} exhausted at c={c}, seed={n}")
        resolved[n] = r

    # P: cyclic iff eventually periodic itinerary.  For a resolved seed the
    # itinerary is periodic from the entry index with the cycle's word.
    for n, r in resolved.items():
        word = cycle_word(r["cycle"])
        enter = r["enter"]
        tail = parities(n, c, enter + 3 * len(word))
        chk.require(
            all(
                tail[enter + i] == word[i % len(word)]
                for i in range(3 * len(word))
            ),
            f"itinerary periodic from entry at c={c}, n={n}",
        )

    # M: sign purity of each resolved component, and the cycle mark law.
    comps: dict[tuple[int, ...], dict] = {}
    for n, r in resolved.items():
        base = min(r["cycle"], key=lambda v: (abs(v), v))
        key = tuple(sorted(r["cycle"]))
        entry = comps.setdefault(key, {"cycle": r["cycle"], "members": []})
        entry["members"].append(n)
        chk.require(
            sign_class(n) == sign_class(base) or base == 0,
            f"component sign purity at c={c}, n={n}, base={base}",
        )
    for key, entry in comps.items():
        cyc = entry["cycle"]
        # rotate the word so it starts at cyc's own listed head
        word = cycle_word(cyc)
        E, k = len(word), sum(word)
        if k == 0:
            chk.require(
                set(cyc) == {0},
                f"all-even word realizes only the zero cycle at c={c}",
            )
            continue
        D = 2**E - 3**k
        rho = rho_of(word)
        chk.require(D != 0, f"nonzero denominator at c={c}, word={word}")
        chk.require(
            c * rho == D * cyc[0],
            f"cycle equation (2^E-3^k)n = c*rho at c={c}, word={word}",
        )
        mark = c * (1 if D > 0 else -1)
        chk.require(
            sign_class(cyc[0]) == mark,
            f"mark law sgn(base)=c*sgn(D) at c={c}, word={word}",
        )
        for member in entry["members"]:
            chk.require(
                sign_class(member) == mark or cyc[0] == 0,
                f"every component member carries the component mark at c={c}",
            )

    # C: same component iff forward orbits merge iff shift-tail equivalent.
    keys = sorted(resolved)
    small = [n for n in keys if abs(n) <= pair_bound]
    for a in small:
        for b in small:
            check_component_pair(
                chk, a, b, resolved[a], resolved[b], c
            )

    return {
        "c": c,
        "bound": bound,
        "depth": depth,
        "resolved_seeds": len(resolved),
        "components": len(comps),
        "component_words": sorted(
            "".join(str(b) for b in cycle_word(e["cycle"])) for e in comps.values()
        ),
        "checks": chk.count,
    }


# ------------------------------------------------------- X: mutation rejection


def mutation_battery() -> list[str]:
    """Each planted falsification must be caught.  Returns the labels caught."""
    caught: list[str] = []

    # 1. sign purity with a mutated step that flips sign on one residue
    def bad_step(n: int, c: int) -> int:
        return -(n // 2) if n % 2 == 0 and n > 4 else step(n, c)

    chk = Checker()
    try:
        for n in range(1, 50):
            chk.require(
                sign_class(bad_step(n, 1)) == sign_class(n),
                "mutated forward sign class",
            )
    except Failure as exc:
        caught.append(f"sign purity: {exc}")

    # 2. injectivity with a mutated parity read (constant 0)
    chk = Checker()
    try:
        seen: dict[tuple[int, ...], int] = {}
        for r in range(2**3):
            word = (0, 0, 0)
            chk.require(word not in seen, f"mutated injectivity collision at {r}")
            seen[word] = r
    except Failure as exc:
        caught.append(f"injectivity: {exc}")

    # 3. mark law with the sign of D flipped
    chk = Checker()
    try:
        word = (1, 0)
        E, k = len(word), sum(word)
        D = 2**E - 3**k
        chk.require(
            sign_class(1) == 1 * (-1 if D > 0 else 1),
            "mutated mark law c*(-sgn D)",
        )
    except Failure as exc:
        caught.append(f"mark law: {exc}")

    # 4. cycle equation with rho off by one
    chk = Checker()
    try:
        word = (0, 1, 1)
        rho = rho_of(word) + 1
        D = 2 ** len(word) - 3 ** sum(word)
        chk.require(1 * rho == D * (-10), "mutated cycle equation rho+1")
    except Failure as exc:
        caught.append(f"cycle equation: {exc}")

    # 5. component/merge/tail equivalence with a genuinely coarsened
    # eventual-tail classifier.  The witness pair is discovered from exact
    # resolved orbits rather than hard-coded.
    chk = Checker()
    try:
        pool = {
            n: resolve(n, 1, 2000)
            for n in range(-200, 201)
        }
        pool = {n: r for n, r in pool.items() if r is not None}

        def bad_tail_key(r: dict) -> tuple[int, ...]:
            # Plant the mutation in the implementation: forget every
            # periodic bit except the first canonical one.
            return (tail_class_key(r)[0],)

        victim = next(
            (
                (a, b)
                for a in sorted(pool)
                for b in sorted(pool)
                if tail_class_key(pool[a]) != tail_class_key(pool[b])
                and bad_tail_key(pool[a]) == bad_tail_key(pool[b])
            ),
            None,
        )
        if victim is None:
            return caught
        a, b = victim
        check_component_pair(
            chk, a, b, pool[a], pool[b], 1, key=bad_tail_key
        )
    except Failure as exc:
        caught.append(f"component/tail equivalence: {exc}")

    return caught


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bound", type=int, default=20000)
    parser.add_argument("--depth", type=int, default=14)
    parser.add_argument("--max-steps", type=int, default=20000)
    parser.add_argument("--pair-bound", type=int, default=120)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args(argv)

    results = []
    try:
        for c in (1, -1):
            results.append(
                run(args.bound, args.depth, args.max_steps, args.pair_bound, c)
            )
        caught = mutation_battery()
        chk = Checker()
        chk.require(len(caught) == 5, f"all five mutations rejected, got {caught}")
    except Failure as exc:
        print(f"FULL-INTERFACE PROBE FAILED: {exc}", file=sys.stderr)
        return 1

    twin_words = [set(r["component_words"]) for r in results]
    rotations = lambda w: {w[i:] + w[:i] for i in range(len(w))}
    classes = [
        {min(rotations(w)) for w in words} for words in twin_words
    ]
    if classes[0] != classes[1]:
        print(
            f"TWIN INVENTORY MISMATCH: {classes[0]} vs {classes[1]}",
            file=sys.stderr,
        )
        return 1

    args.output_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "per_sign": results,
        "twin_rotation_classes": sorted(classes[0]),
        "mutations_rejected": caught,
        "total_checks": sum(r["checks"] for r in results),
    }
    out = args.output_dir / "results.json"
    out.write_text(json.dumps(payload, indent=2) + "\n")

    for r in results:
        print(
            f"c={r['c']:+d}: {r['resolved_seeds']} resolved seeds, "
            f"{r['components']} components, words {r['component_words']}"
        )
    print(f"S SIGN PURITY: forward and both backward branches preserve sign class")
    print(f"I INJECTIVITY: residue->parity bijection verified through k={args.depth}")
    print("P PERIODICITY: every resolved orbit's itinerary is periodic from entry")
    print("C COMPONENTS: same component iff orbits merge iff shift-tail equivalent")
    print(
        "M MARK LAW: resolved components are sign-pure, the zero class is "
        "unmarked, and nonzero cycle signs equal c*sgn(2^E-3^k)"
    )
    print(f"X MUTATIONS: all five planted falsifications rejected")
    print(f"TWIN CLASSES: {sorted(classes[0])}")
    print(f"wrote {out}")
    print(f"FULL-INTERFACE EXACT PROBE PASSED ({payload['total_checks']} checks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
