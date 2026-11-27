"""Word-dependent occurrence cover for a potential-minimal original source.

The tail has <=R odd steps and strictly improves the FULL original multiplier.
At each fixed carry cap all such tails are enumerated, with no exponent cap
other than the improvement inequality. The ternary phase remains that of n.
"""
from collections import Counter, deque
from pathlib import Path
from time import monotonic
import json
from .occurrence import Bank, need
from .dynamics import forward_block

HERE = Path(__file__).resolve().parents[1]


def phase_records(bank, radius):
    records = {}
    raw = 0
    for i, (s, K) in enumerate(bank.states):
        kept = {}
        for r in range(1, radius+1):
            mod = 3**r
            total = (mod-1).bit_length()-1-s
            if total < r:
                continue
            def visit(j, E, D, path):
                nonlocal raw
                if j == r:
                    raw += 1
                    coef, C = 2**(s+E), 2**E*K-D
                    rho = -C*pow(coef, -1, mod) % mod
                    if any((h, rho % 3**h) in kept for h in range(1, r+1)):
                        return
                    kept[r, rho] = {"r": r, "rho": rho, "state": (s, K),
                                    "path": path, "E": E, "C": C}
                    return
                for e in range(1, total-E-(r-j-1)+1):
                    visit(j+1, E+e, 2**e*D+3**j, path+(e,))
            visit(0, 0, 0, ())
        records[i] = kept
    return records, raw


def classify(bank, initial):
    if not initial:
        return {"unavoidable": False, "empty_word": "", "states": 0}
    seen = {initial}
    todo = deque([(initial, "")])
    while todo:
        mask, word = todo.popleft()
        if mask & bank.root:
            continue
        for d in (2, 3):
            nxt = bank.pre(mask, d)
            if not nxt:
                return {"unavoidable": False, "empty_word": word+str(d),
                        "states": len(seen)}
            if not nxt & bank.root and nxt not in seen:
                seen.add(nxt)
                todo.append((nxt, word+str(d)))
    return {"unavoidable": True, "empty_word": None, "states": len(seen)}


def run(cap=8, radius=12):
    start = monotonic()
    bank = Bank(cap)
    records, raw = phase_records(bank, radius)
    modulus = 3**radius
    masks = [0]*modulus
    for i, entries in records.items():
        for (r, rho) in entries:
            for z in range(rho, modulus, 3**r):
                masks[z] |= 1 << i
    counts = Counter(masks)
    classes = {mask: classify(bank, mask) for mask in counts}
    safe = sum(counts[mask] for mask in counts if classes[mask]["unavoidable"])
    source_rows = []
    for n in (1, 3, 27, 39, 1275, 753147, 16324603, 1644539,
              188629308582567, 619468888059):
        mask = masks[n % modulus]
        # Witnesses are checked at this SAME original ordinary n.
        tail_witnesses = []
        for i in range(len(bank.states)):
            if not (mask >> i & 1):
                continue
            s, K = bank.states[i]
            entry = next(v for (r, rho), v in records[i].items() if n % 3**r == rho)
            y = 2**s*n+K
            for e in entry["path"]:
                need((2**e*y-1) % 3 == 0, "full tail integrality")
                y = (2**e*y-1)//3
                need(y > 0 and y % 2 == 1, "full tail positivity")
            need(3**entry["r"] > 2**(s+entry["E"]), "original price improvement")
            tail_witnesses.append({**entry, "m": y})
        source_rows.append({"n": n, "targets": bank.decode(mask),
                            "avoidance": classes[mask], "tails": tail_witnesses})
    # Compare the complete occurrence game with the intersection of all
    # two-block banks used by the older universal cover.
    from .banks import word_bank
    universal = set(bank.states)
    for a in (2, 3):
        for b in (2, 3):
            universal &= set(word_bank((a, b), cap))
    umask = sum(1 << bank.index[z] for z in universal)
    static = sum(counts[mask] for mask in counts if mask & umask)
    new_rows = []
    for residue, mask in enumerate(masks):
        if mask & umask or not classes[mask]["unavoidable"]:
            continue
        graph, seen, todo = [], set(), [mask]
        while todo:
            state = todo.pop()
            if state in seen or state & bank.root:
                continue
            seen.add(state)
            nxt = {str(d): bank.pre(state, d) for d in (2, 3)}
            graph.append({"state": bank.decode(state),
                          "next": {d: bank.decode(z) for d, z in nxt.items()}})
            todo.extend(nxt.values())
        tails = [v for i, recs in records.items() if mask >> i & 1
                 for (r, rho), v in recs.items() if residue % 3**r == rho]
        new_rows.append({"residue": residue, "modulus": modulus,
                         "targets": bank.decode(mask), "graph": graph, "tails": tails})
    out = {"cap": cap, "radius": radius, "modulus": modulus,
           "bank_size": len(bank.states), "raw_tail_words": raw,
           "distinct_target_sets": len(counts), "static_cover": static,
           "occurrence_cover": safe, "new_covered": safe-static,
           "empty_at_start": counts.get(0, 0),
           "nonempty_but_extinguishable": modulus-safe-counts.get(0, 0),
           "max_extinction_word": max((len(v["empty_word"]) for v in classes.values()
                                        if v["empty_word"] is not None), default=0),
           "sources": source_rows, "seconds": monotonic()-start}
    print(json.dumps({k: v for k, v in out.items() if k != "sources"}), flush=True)
    for row in source_rows:
        print(json.dumps({k: v for k, v in row.items() if k != "tails"}), flush=True)
    out["new_classes"] = new_rows
    return out
