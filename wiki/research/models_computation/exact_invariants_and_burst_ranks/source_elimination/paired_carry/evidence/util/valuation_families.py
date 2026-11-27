"""Focused exact tests of valuation exits and inverse-overlap repairs.

These are finite tests of the symbolic clauses in report.md, never a claim
of total admission. Explicit checks remain active under Python -O.
"""



from .common import need


def v2(n):
    need(n > 0, "positive valuation input")
    return (n & -n).bit_length() - 1


def native(x, word, m=3, c=1):
    path = [x]
    for letter in word:
        need((x % 2 == 0) == (letter == "E"), "native letter")
        x = x // 2 if letter == "E" else (m * x + c) // 2
        need(x > 0, "ordinary positive endpoint")
        path.append(x)
    return x, path


def valuation(z):
    need(z > 0 and z % 2 == 1, "ordinary odd z")
    h = v2(3 * z + 1)
    w = (3 * z + 1) >> h
    x = 9 * z + 2
    a, _ = native(x, "O" * h)
    b, _ = native(z, "O" + "E" * (h - 1))
    need(a == 3 ** (h + 1) * w - 1 and b == w, "joint valuation exit")
    s = v2(a)
    xp, _ = native(a, "E" * s)
    D = 3 * w * ((1 << (h + s)) - 3**h) - ((1 << s) - 1)
    need(D == (1 << s) * x - a, "exact decrease difference")
    need((xp < x) == (D > 0), "necessary and sufficient decrease")
    return {"z": z, "source": x, "h": h, "w": w, "s": s,
            "source_exit": xp, "paid_exit": b, "decreases": xp < x, "D": D}


def main():
    out = {}
    entries = []
    for a, w in [(1, 5), (2, 3), (3, 1), (4, 3)]:
        original = (1 << a) * w - 1
        z = (3 ** (a - 1) * w - 1) // 4
        need(z > 0 and 4 * z + 1 == 3 ** (a - 1) * w, "adjacent integral entrance")
        previous, _ = native(original, "O" * a + "E")
        paid, _ = native(original - 1, "E" + "O" * (a - 1) + "EE")
        need(previous == 6 * z + 1 and paid == z, "adjacent inherited-price pair")
        need(native(previous, "O")[0] == 9 * z + 2, "native immediate predecessor")
        need((previous < original) == (a == 1), "exact inherited-price threshold")
        entries.append({"a": a, "w": w, "original": original, "z": z,
                        "expanded_source": 9 * z + 2, "predecessor": previous,
                        "predecessor_paid_by_original_rank": previous < original})
    out["inherited_price_entries"] = entries
    out["valuation_clauses"] = [valuation(z) for z in [1, 3, 9, 17, 229, 3477]]
    admitted = []
    for h, w in [(1, 5), (2, 7), (4, 43), (6, 163)]:
        z = ((1 << h) * w - 1) // 3
        need(3 * z + 1 == (1 << h) * w, "source integrality")
        xp, _ = native(9 * z + 2, "O" * h + "E" * h)
        need(xp == (3 ** (h + 1) * w - 1) // (1 << h), "unbounded block formula")
        need(xp < 9 * z + 2, "unbounded block decreases")
        admitted.append({"h": h, "w": w, "z": z, "source_exit": xp})
    out["unbounded_Eh_clause"] = admitted
    thin = []
    for z, word in [(2, "E"), (3, "OE"), (9, "OOEE"), (25, "OOEE"), (1, "OOEOE"), (33, "OOEOE")]:
        xp, _ = native(9 * z + 2, word)
        need(xp < 9 * z + 2, "thin clause decreases")
        thin.append({"z": z, "word": word, "endpoint": xp})
    out["thin_clauses"] = thin
    hard = []
    for h in [2, 4, 6, 8]:
        z = ((1 << h) - 1) // 3
        x = 3 * (1 << h) - 1
        head, _ = native(z, "O" + "E" * (h - 1))
        first, _ = native(x, "O" * h + "E")
        need(head == 1 and first == (3 ** (h + 1) - 1) // 2, "paid one head")
        need(first > x, "first packet expands")
        second, _ = native(first, "O" + "E" * v2(h + 2))
        need(second == (3 ** (h + 2) - 1) // (1 << (2 + v2(h + 2))), "second packet formula")
        need((second > x) == (h >= 4), "second packet threshold fixtures")
        hard.append({"h": h, "z": z, "source": x, "first": first, "second": second})
    out["paid_head_one_complement"] = hard
    # First inverse-overlap test: the e=1 bound admits a real native identity.
    inverse = []
    for w in [3, 19, 35]:
        a, _ = native(3 * w - 1, "EEEO")
        b, _ = native(w, "OOEE")
        need(a == b == (9 * w + 5) // 16, "inverse-overlap first test")
        inverse.append({"w": w, "meeting": a})
    out["inverse_overlap_e1"] = inverse
    shadow = []
    for r in [0, 1, 3, 4, 5, 7, 15]:
        J = 6 * r + 1
        L = J + 3
        z = ((1 << L) - 7) // 9
        x = 9 * z + 2
        need(x == (1 << L) - 5, "terminal-head family")
        q = (2 * x - 1) // 3
        need(3 * q == 2 * x - 1 and q == 6 * z + 1, "full-bank predecessor integrality")
        need(0 < q < x and q % 2 == 1, "full-bank predecessor smaller and odd")
        need(native(q, "O")[0] == x, "full-bank immediate admission")
        head, _ = native(z, "OEO" + "E" * J)
        A, path = native(x, "OOE" * (2 * r + 1) + "O")
        need(head == 1 and A == 3 ** (4 * r + 3) - 7, "negative-cycle shadow exit")
        need(min(path) == x, "no early source descent")
        need(v2(A) == 2, "first complementary halving")
        B, _ = native(A, "EE")
        need(B == (3 ** (4 * r + 3) - 7) // 4, "B formula")
        need((B > x) == (r >= 4), "B threshold fixtures")
        need(v2(B + 1) == 1, "one next odd letter")
        C0, _ = native(B, "O")
        need(C0 == (3 ** (4 * r + 4) - 17) // 8, "next carry 17")
        row = {"r": r, "z": z, "source": x, "smaller_paid_predecessor": q,
               "full_bank_meeting_clocks": [0, 1], "A": A, "B": B, "after_next_O": C0}
        if r % 2 == 1:
            need(v2(C0) == 1, "odd r fixes one E")
            C, _ = native(C0, "E")
            need(C == (3 ** (4 * r + 4) - 17) // 16, "C formula")
            need((C > x) == (r >= 5), "C threshold fixtures")
            k = v2(r + 1)
            need(v2(C + 1) == k, "next adaptive odd-run length")
            D, _ = native(C, "O" * k)
            need(D == (3 ** (4 * r + 4 + k) - 3**k - (1 << (k + 4))) // (1 << (k + 4)), "adaptive carry formula")
            s = v2(D)
            E, _ = native(D, "E" * s)
            row.update(C=C, k=k, next_even=D, next_halving=s, next_odd=E,
                       next_odd_above_original=E > x)
        shadow.append(row)
    out["repair_after_paid_shadow"] = shadow
    subfamily = []
    old_A = None
    for k in range(6):
        A = (3 ** (1 << (k + 2)) - 1) // (1 << (k + 4))
        need(A % 8 == 5, "stable normalized power residue")
        if old_A is not None:
            need(A == old_A + (1 << (k + 2)) * old_A**2, "normalized power recurrence")
        D = 3**k * A - 1
        need(v2(D) == (1 if k % 2 else 2), "all-k complementary valuation formula")
        if k >= 3:
            r = (1 << k) - 1
            z = ((1 << (6 * r + 4)) - 7) // 9
            x = 9 * z + 2
            endpoint = D >> v2(D)
            need(endpoint > x, "restricted third forward repair has no descent")
            subfamily.append({"k": k, "r": r, "z": z, "source": x,
                              "A_k": A, "next_halving": v2(D), "endpoint": endpoint})
        old_A = A
    out["unbounded_third_repair_complement"] = subfamily
    need(native(2, "E", 3, -1)[0] == 1, "3x-1 paid head")
    need(native(20, "EE", 3, -1)[0] == 5, "3x-1 source cycle entry")
    need(native(5, "OOE", 3, -1)[0] == 5, "3x-1 closed cycle")
    need(native(30, "EOEOEEEEOEEE", 5, 1)[0] == 1, "5x+1 paid head")
    need(native(272, "EEEE", 5, 1)[0] == 17, "5x+1 source cycle entry")
    need(native(17, "OOEEOEE", 5, 1)[0] == 17, "5x+1 cycle17")
    need(native(13, "OOOEEEE", 5, 1)[0] == 13, "5x+1 cycle13")
    out["controls"] = {"3x-1_H9": {"z": 2, "source": 20, "paid_word": "E", "source_entry": "EE", "source_cycle": "OOE"},
                       "5x+1_H9": {"z": 30, "source": 272, "paid_word": "EOEOEEEEOEEE", "source_entry": "EEEE", "source_cycle": "OOEEOEE"}}
    return out
