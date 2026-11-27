"""Complete source searches for at most two nonempty even runs.

The bounds come from the unchanged original rank R, not a chosen word cap.
Every retained integral candidate is replayed with its literal parity guards.
"""

from .arithmetic import check_canonical_rank, replay, require, vp


def even_cutoff(z, R, H):
    require(z > 0 and R > 1, "invalid inverse-search input")
    cutoff = 0
    while 2**(cutoff + 1 + H) * z < 3**H * R:
        cutoff += 1
    require(2**(cutoff + 1 + H) * z >= 3**H * R,
            "even-run cutoff omitted an admissible length")
    if cutoff:
        require(2**(cutoff + H) * z < 3**H * R,
                "even-run cutoff is not the exact necessary bound")
    return cutoff


def one_even_run(y, R):
    """Enumerate all Q<R arriving by O^s E^e O^t, s,e>=1,t>=0."""
    require(y > 0 and R > 1, "invalid one-run target")
    H = (R - 1).bit_length() - 1
    require(2**H <= R - 1 < 2**(H + 1), "incorrect source odd-run bound")
    hits, candidates, cutoffs = [], 0, []
    for t in range(vp(y + 1, 3) + 1):
        z = 2**t * (y + 1) // 3**t - 1
        require(z > 0, "nonpositive inverse odd cut")
        emax = even_cutoff(z, R, H)
        cutoffs.append({"t": t, "z": z, "emax": emax})
        for e in range(1, emax + 1):
            shifted = 2**e * z + 1
            s = vp(shifted, 3)
            if not s:
                continue
            Q = 2**s * (shifted // 3**s)
            word = "O" * s + "E" * e + "O" * t
            check_canonical_rank(Q)
            require(replay(Q - 1, word)[-1] == y, "one-run literal merger")
            candidates += 1
            if Q < R:
                hits.append({"Q": Q, "s": s, "e": e, "t": t, "word": word})
    return {"hits": hits, "native_candidates": candidates, "cutoffs": cutoffs}


def two_even_runs(y, R):
    """Enumerate all Q<R arriving by O^s E^e O^t E^f O^r.

    Here s,t,e,f>=1 and r>=0. A Q<R source has s<=H. Its first odd
    endpoint n1 satisfies n1+1<=M1; the next odd start n2 satisfies
    n2+1<=M2. Hence t<=J and the second odd endpoint n3<=M3. At a
    terminal odd cut z, n3=2^f*z bounds f. The original-rank bound
    then bounds e exactly as in one_even_run.
    """
    require(y > 0 and R > 1, "invalid two-run target")
    H = (R - 1).bit_length() - 1
    M1 = 3**H * (R - 1) // 2**H
    M2 = (M1 - 1) // 2 + 1
    J = M2.bit_length() - 1
    M3 = 3**J * M2 // 2**J - 1
    require(2**H <= R - 1 < 2**(H + 1), "incorrect first odd-run bound")
    require(2**J <= M2 < 2**(J + 1), "incorrect second odd-run bound")
    hits, candidates, branches, max_e, max_f = [], 0, 0, 0, 0
    for r in range(vp(y + 1, 3) + 1):
        z = 2**r * (y + 1) // 3**r - 1
        require(z > 0, "nonpositive terminal inverse odd cut")
        fmax = (M3 // z).bit_length() - 1 if M3 >= z else -1
        require(2**(fmax + 1) * z > M3, "second even-run cutoff incomplete")
        if fmax >= 0:
            require(2**fmax * z <= M3, "second even-run cutoff too large")
        max_f = max(max_f, fmax)
        for f in range(1, fmax + 1):
            middle_shift = 2**f * z + 1
            for t in range(1, vp(middle_shift, 3) + 1):
                x = 2**t * middle_shift // 3**t - 1
                emax = even_cutoff(x, R, H)
                max_e = max(max_e, emax)
                branches += 1
                for e in range(1, emax + 1):
                    shifted = 2**e * x + 1
                    s = vp(shifted, 3)
                    if not s:
                        continue
                    Q = 2**s * (shifted // 3**s)
                    word = "O" * s + "E" * e + "O" * t + "E" * f + "O" * r
                    check_canonical_rank(Q)
                    require(replay(Q - 1, word)[-1] == y, "two-run literal merger")
                    candidates += 1
                    if Q < R:
                        hits.append({"Q": Q, "s": s, "e": e, "t": t,
                                     "f": f, "r": r, "word": word})
    return {"hits": hits, "native_candidates": candidates,
            "middle_branches": branches, "maximum_e_cutoff": max_e,
            "maximum_f_cutoff": max_f,
            "bounds": {"H": H, "M1": M1, "M2": M2, "J": J, "M3": M3}}
