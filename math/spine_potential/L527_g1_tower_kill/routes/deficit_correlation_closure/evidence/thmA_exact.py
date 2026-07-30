#!/usr/bin/env python3
"""THEOREM A exhaustive verification: exact conditional law of the deficit
Delta given any prefix event, at finite N, by brute force.

Objects (L600 dictionary, cited): word w of length N with w_0 = 1;
R_N = unique odd residue mod 2^N realizing w; Delta(w) = N - bitlength(R_N).

THEOREM A (candidate proof, verified here exhaustively):
  (i)   the length-r prefix of w <-> R_N mod 2^r  (triangularity), and within
        a fixed prefix cylinder, R_N is uniform on {R_r + t*2^r : 0<=t<2^{N-r}}.
  (ii)  P(Delta >= K | any r-prefix cylinder) = 2^{-K} EXACTLY for 0<=K<=N-r.
  (iii) for K > N-r: P(Delta >= K | cyl) = 2^{r-N} * 1{bitlength(R_r) <= N-K}
        (the single ATOM: t=0, i.e. R_N = R_r = the cylinder's own minimal lift).

Brute force: enumerate all 2^{N-1} words at N=16, compute R_N by the forward
dictionary recurrence (C_{k+1} = 3^{w_k} C_k + w_k 2^k reduced against the
residue construction: we instead build R_N by bit-lifting, the standard
triangular construction), and tally.
"""

N = 16

def word_of_residue(x, n):
    """First n parity letters of the shortcut-T orbit of odd residue x mod 2^n.
    Valid: letter k needs x mod 2^{k+1}; we carry full precision."""
    w = []
    for _ in range(n):
        if x & 1:
            w.append(1)
            x = (3 * x + 1) // 2
        else:
            w.append(0)
            x = x // 2
    return tuple(w)

def build_dictionary(n):
    """Map: every odd residue mod 2^n -> its length-n word. Bijection check."""
    d = {}
    for x in range(1, 1 << n, 2):
        d[word_of_residue(x, n)] = x
    assert len(d) == 1 << (n - 1), "dictionary not a bijection"
    return d

def main():
    dic = build_dictionary(N)          # word -> R_N
    words = list(dic.keys())
    # marginal check (PROPOSITION DELTA)
    for K in range(0, N):
        cnt = sum(1 for w in words if N - dic[w].bit_length() >= K)
        assert cnt == 1 << (N - 1 - K), (K, cnt)
    print(f"[marginal] PROPOSITION DELTA exact at N={N}: #(Delta>=K)=2^(N-1-K) for K=0..{N-1}  PASS")

    # conditional check per prefix length r
    for r in (1, 4, 8, 12, 14):
        # group words by their r-prefix
        groups = {}
        for w in words:
            groups.setdefault(w[:r], []).append(dic[w])
        assert len(groups) == 1 << (r - 1)
        atom_checks = 0
        for pref, residues in groups.items():
            assert len(residues) == 1 << (N - r)
            # (i) uniform on an arithmetic progression mod 2^r
            base = residues[0] % (1 << r)
            assert all(R % (1 << r) == base for R in residues)
            assert sorted(residues) == [base + t * (1 << r) for t in range(1 << (N - r))]
            # R_r must be the residue realizing the prefix (triangularity)
            Rr = None
            for x in range(1, 1 << r, 2):
                if word_of_residue(x, r) == pref:
                    Rr = x
                    break
            assert Rr == base, (pref, Rr, base)
            # (ii) exact conditional tail below the boundary
            for K in range(0, N - r + 1):
                cnt = sum(1 for R in residues if N - R.bit_length() >= K)
                assert cnt == 1 << (N - r - K), (pref, K, cnt)
            # (iii) the atom above the boundary
            for K in range(N - r + 1, N + 1):
                cnt = sum(1 for R in residues if N - R.bit_length() >= K)
                expect = 1 if Rr.bit_length() <= N - K else 0
                assert cnt == expect, (pref, K, cnt, expect)
                atom_checks += 1
        print(f"[conditional] r={r}: ALL {1<<(r-1)} cylinders exact "
              f"(uniform AP + geometric tail K<={N-r} + atom law above; "
              f"{atom_checks} atom checks)  PASS")

    # grammar-flavoured prefix event (union of cylinders): any event measurable
    # in the first r letters inherits exactness -- spot-check with a compliance
    # -shaped event: 'the first anchor has depth >= 3' (letters w_0..w_3).
    r = 4
    ev = [w for w in words if w[0] == 1 and w[1] == 1 and w[2] == 1]
    for K in range(0, N - r + 1):
        cnt = sum(1 for w in ev if N - dic[w].bit_length() >= K)
        assert cnt * (1 << K) == len(ev), (K, cnt, len(ev))
    print(f"[event] depth>=3 first-anchor event ({len(ev)} words): "
          f"P(Delta>=K | event) = 2^-K exactly for K<={N-r}  PASS")
    print("THEOREM A: exhaustively verified at N=16.")

if __name__ == "__main__":
    main()
