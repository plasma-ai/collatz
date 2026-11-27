"""Exact forward-word, original-guard and positive-center obligations."""

import importlib.util
from fractions import Fraction as F
from itertools import product
from pathlib import Path

DEPENDENCY = (Path(__file__).resolve().parents[3] / "L5498_shadow_phase_switch"
              / "evidence" / "util" / "phase_switch.py")
SPEC = importlib.util.spec_from_file_location("held_phase_switch", DEPENDENCY)
PHASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PHASE)

MODES = {
    "3.0": (1, F(8), -2, 7), "3.1": (0, F(11), -3, 29),
    "3.2": (3, F(53), -1, 5), "4.0": (-1, F(7, 3), -4, 29),
    "4.1": (1, F(4), -2, 5), "4.2": (2, F(17), -2, 7),
    "5.0": (0, F(12), -3, 29), "5.1": (2, F(19), -1, 5),
    "5.2": (3, F(80), -1, 7),
}
MACROS = {
    "C": ("OOEOEOOE", "OOOOOEEE", 243, 211, 8, 95),
    "X": ("OOOEOOOEEEO", "OOEOOOEEEOO", 2187, 5143, 11, 2011),
}
TERMINAL = ("EEOEEOEE", "EEEOEEEO")
Q6 = "EOEOOEEOOEOOOOOOOOEOOEOEEEEOEE"
EXIT = ((0, F(6)), (0, F(9)), (-1, F(40, 3)), (2, F(62)),
        (0, F(10)), (0, F(15)), (-1, F(67, 3)), (1, F(101)),
        (1, F(50)), (2, F(26)), (0, F(4)))


def step(x):
    x = F(x)
    odd = x.numerator % 2
    return ((3*x+1)/2 if odd else x/2), odd


def trace(x, length):
    word = ""
    for _ in range(length):
        x, odd = step(x)
        word += "O" if odd else "E"
    return x, word


def center_word(x, cap=10000):
    word = ""
    while x != 1 and len(word) < cap:
        x, odd = step(x)
        word += "O" if odd else "E"
    if x != 1:
        raise RuntimeError("finite center calibration cap")
    return word


def v2(x):
    if not x:
        raise ValueError("zero valuation")
    return (abs(x) & -abs(x)).bit_length()-1


def pair_edge(a, b, parity):
    if parity == 0:
        return (a, b/2) if b.numerator % 2 == 0 else (a+1, (3*b+1)/2)
    if b.numerator % 2 == 0:
        return a, (3*b+1-F(3)**a)/2
    return a-1, (b-F(3)**(a-1))/2


def mixed_guard(word):
    p, bits = 296, 9
    for letter in reversed(word):
        _, _, a, b, t, _ = MACROS[letter]
        bits += t
        p = ((1 << t)*p-b)*pow(a, -1, 1 << bits) % (1 << bits)
    return p, bits


def original_guard(q, r, word):
    p, bits = mixed_guard(word)
    m = (2*p+29)*pow(3, -2*r, 1 << (bits+1)) % (1 << (bits+1))
    length = 3*q+3*r+21+8*word.count("C")+11*word.count("X")
    mod = 1 << (length+1)
    d = -6+(1 << (3*r))*m
    y = (((1 << (3*q+11))*(10*d-1)-483*3**(q+2))
         * pow(5*3**(q+5), -1, mod)) % mod
    a = PHASE.lift_power3(y, length+1)
    jmod = 1 << (length-3)
    j = ((a-PHASE.A0)//4)*pow(PHASE.ASTEP//4, -1, jmod) % jmod
    return {"q": q, "r": r, "word": word, "L": length, "P": p,
            "P_bits": bits, "M": m, "Y": y, "Y_bits": length+1,
            "A": a, "A_modulus": 1 << (length-1), "j": j, "j_modulus": jmod}


def even_guard(q, r, s, h):
    cw = PHASE.companion_word(q, r)+PHASE.EXIT[min(q, 5)][s][0]
    length = len(cw)
    aa, bb = PHASE.affine(cw)
    an, bn = int(aa*(1 << length)), int(bb*(1 << length))
    bits = length+h+1
    mod = 1 << bits
    y = (((1 << (length+h))-bn+an)*pow(9*an, -1, mod)) % mod
    a = PHASE.lift_power3(y, bits)
    jmod = 1 << (bits-4)
    j = ((a-PHASE.A0)//4)*pow(PHASE.ASTEP//4, -1, jmod) % jmod
    return {"q": q, "r": r, "s": s, "h": h, "entry_clock": length,
            "Y": y, "bits": bits, "A": a, "j": j, "j_modulus": jmod}


def exceptional_word(mode, r):
    a, b, shift, f = MODES[mode]
    n = (f*3**(r+shift)-1)//2
    length = max(len(center_word(b)), len(center_word(n)))+2
    return trace(n, length)[1]


def twofold():
    q, r, h = 5, 14, 104
    d = -6+F(29)*F(8, 9)**r
    yc = (F(2**(3*q+11))*(10*d-1)/3**(q+2)-483)/135
    _, first_third = trace(81*yc-1, 174)
    _, second_source = trace(F(2)-F(3)**(-12), 36)
    _, second_third = trace(F(2)-F(3)**(-11), 36)
    cw = PHASE.companion_word(q, r)+"O"
    aa, bb = PHASE.affine(cw)
    an, bn = int(aa*2**70), int(bb*2**70)
    w = -pow(3, -63, 1 << 36) % (1 << 36)
    p = (1 << h)*w
    y = ((1 << 70)*p-bn+an)*pow(9*an, -1, 1 << 210) % (1 << 210)
    a = PHASE.lift_power3(y, 210)
    jmod = 1 << 206
    j = ((a-PHASE.A0)//4)*pow(PHASE.ASTEP//4, -1, jmod) % jmod
    return {"first_third": first_third, "second_source": second_source,
            "second_third": second_third, "Y": y, "bits": 210,
            "A": a, "j": j, "j_modulus": jmod}


def run(check, data):
    native = lambda x, word: PHASE.native(x, word, check)
    # Whole q=6 entry: same affine expression and full native cylinder.
    sw = PHASE.W+"OEE"*6+"OEO"
    sa, sb = PHASE.affine(sw)
    ca, cb = PHASE.affine(Q6)
    check(sa == ca/3**6 and sb-7*sa == cb-ca, "whole q-six affine identity")
    check(data["q6_companion_word"] == Q6, "retained q-six word")
    yc = PHASE.center(6)
    check(native(yc-7, sw) == native(yc/3**6-1, Q6) == -5,
          "q-six native center")
    yy = PHASE.residue(yc, 30)
    for lift in range(1, 5):
        j = -yy*pow(1 << 30, -1, 3**6) % (3**6)
        y = yy+(j+lift*3**6)*(1 << 30)
        check(y % 3**6 == 0, "q-six literal integer companion calibration")
        check(native(y-7, sw) == native(y//3**6-1, Q6), "q-six positive cylinder")
        check(v2(135*y+483) == 29, "q-six exact entry valuation")
    aclass = PHASE.lift_power3(yy, 30)
    jclass = ((aclass-PHASE.A0)//4)*pow(PHASE.ASTEP//4, -1, 1 << 26) % (1 << 26)
    actual_a = PHASE.A0+PHASE.ASTEP*jclass
    check(pow(3, actual_a, 1 << 30) == yy and actual_a % 256 == 187,
          "q-six actual original exponent lift")

    for name, (sw, cw, a, b, t, p0) in MACROS.items():
        ac, bc = PHASE.affine(cw)
        ass, bs = PHASE.affine(sw)
        check(ac == ass == F(a, 1 << t) and bc == F(b, 1 << t), "return coefficients")
        check(12*ass+bs == bc+12, "return constant gap")
        for lift in (0, 1, 9, 10000):
            p = p0+(lift << t)
            pp = native(p, cw)
            check(native(p+12, sw) == pp+12, "positive native return")
            check(pp < p if name == "C" else pp > p, "return slope direction")
    a, b, p = 0, F(12), F(-37)
    for s, target in enumerate(EXIT):
        parity = p.numerator % 2
        check(pair_edge(a, b, 1-parity) == target, "complete expanding-block exit")
        a, b = pair_edge(a, b, parity)
        p, _ = step(p)
    check((a, b, p) == (0, 12, -37), "negative-center return used only as a word")

    for count in (1, 2, 5, 12):
        mod = 1 << (8*count+1)
        w = (692+(1 << (8*count)))*pow(28431, -1, mod) % mod
        p, pp = -37+2048*w, -37+2187*w
        check(v2(p+37)//11 == 1 and v2(13*p-211) == 2
              and v2(13*pp-211) == 8*count, "expanding resets contracting valuation")
        mod = 1 << (11*count+1)
        w = (-128+(1 << (11*count)))*pow(243, -1, mod) % mod
        p, pp = 95+256*w, 91+243*w
        check(v2(13*p-211)//8 == 1 and v2(p+37) == 2
              and v2(pp+37) == 11*count, "contracting resets expanding valuation")

    words = ["".join(w) for t in range(6) for w in product("CX", repeat=t)]
    words += ["C"*20, "X"*20, "CX"*10, "XC"*10]
    for i, word in enumerate(words):
        q, r = (5, 7, 12)[i % 3], (14, 16, 23)[i % 3]
        guard = original_guard(q, r, word)
        p, _ = mixed_guard(word)
        ss, pp = F(p+12), F(p)
        for letter in word:
            sw, cw, _, _, _, _ = MACROS[letter]
            ss, pp = native(ss, sw), native(pp, cw)
            check(ss == pp+12, "mixed return retains labels and gap")
        ss, pp = native(ss, TERMINAL[0]), native(pp, TERMINAL[1])
        check(ss == pp and ss.denominator == 1 and int(ss) % 2,
              "mixed odd terminal")
        y = guard["Y"]+(1 << guard["Y_bits"])
        sw = PHASE.source_word(q, r)+"E"+"".join(MACROS[x][0] for x in word)+TERMINAL[0]
        cw = PHASE.companion_word(q, r)+"O"+"".join(MACROS[x][1] for x in word)+TERMINAL[1]
        check(len(sw) == len(cw) == guard["L"], "mixed original clock length")
        ss, pp = native(y-7, sw), native(9*y-1, cw)
        check(ss == pp and ss.denominator == 1 and int(ss) % 2,
              "full original-form odd merger calibration")
        a = PHASE.A0+PHASE.ASTEP*guard["j"]
        b = 3*(a-3)//2
        check(pow(3, a, 1 << guard["Y_bits"]) == guard["Y"], "actual original exponent lift")
        check(a % 256 == 187 and a+2 < b and b >= 72*(guard["L"]+1),
              "original eligibility and sufficient early-height guard")
        check(v2(135*guard["Y"]+483) == 3*q+11, "mixed actual maximal q")
    for guard in data["original_guards"]:
        check(guard == original_guard(guard["q"], guard["r"], guard["word"]),
              "retained original congruence")

    for guard in data["even_guards"]:
        q, r, s, h = (guard[k] for k in ("q", "r", "s", "h"))
        check(guard == even_guard(q, r, s, h), "retained even-run original guard")
        y = guard["Y"]+(1 << guard["bits"])
        sw = PHASE.source_word(q, r)+( "E", "OE", "OOO")[s]
        cw = PHASE.companion_word(q, r)+PHASE.EXIT[min(q, 5)][s][0]
        ss, pp = native(y-7, sw), native(9*y-1, cw)
        check(pp.denominator == 1 and v2(int(pp)) == h, "actual selected even-run length")
        a, b, shift, f = MODES[f"{min(q, 5)}.{s}"]
        k = r+shift
        n = (f*3**k-1)//2
        qq = 3**k*pp+n
        cs, source_run = trace(b, h)
        cn, old_run = trace(n, h)
        check(native(qq, old_run) >= native(ss, source_run), "original-form even-run protection")
        actual_a = PHASE.A0+PHASE.ASTEP*guard["j"]
        check(pow(3, actual_a, 1 << guard["bits"]) == guard["Y"]
              and actual_a % 256 == 187, "even-run actual original exponent lift")

    # Recover the old companion at every mode using complete native prefixes.
    for q in (3, 4, 5, 6, 12):
        r0 = {3: 11, 4: 5, 5: 14}[min(q, 5)]
        for r in (r0, r0+1, r0+7):
            for s in range(3):
                bits = 3*q+12+3*r+s+1
                mod = 1 << bits
                yy = (PHASE.residue(PHASE.center(q), bits)
                      +(1 << (3*q+12+3*r+s))*pow(3, -(q+5), mod)) % mod
                y = yy+mod
                source = native(y-7, PHASE.source_word(q, r)+( "E", "OE", "OOO")[s])
                selected = native(9*y-1, PHASE.companion_word(q, r)+PHASE.EXIT[min(q, 5)][s][0])
                oldword = "EOEEOOEOO"+"EEO"*q+"EEE"+"EOEE"+"O"*(3*r-4)+( "E", "OE", "OOE")[s]
                old = native(y-1, oldword)
                a, b, shift, f = MODES[f"{min(q, 5)}.{s}"]
                k = r+shift
                n = (f*3**k-1)//2
                check(source == F(3)**a*selected+b and old == 3**k*selected+n,
                      "all-nine original old-companion formulas")

    # Universal comparison is proved by these finite bases and the written induction.
    for mode, (a, b, shift, f) in MODES.items():
        q = int(mode[0])
        rbase = {3: 11, 4: 12, 5: 14}[q]
        k = rbase+shift
        n = (f*3**k-1)//2
        word = center_word(b)
        c = F(2*(a+word.count("O"))-len(word)+1, 2)
        check(n*F(2)**(2*c) < 4**k, "positive-center analytic base")
        center, odd = b, 0
        for letter in word:
            check(F(3)**k-F(3)**(a+odd) >= max(0, center-1), "finite source-center prefix base")
            center, o = step(center)
            odd += o
            check(o == (letter == "O"), "native source-center path")
        check(center == 1, "source center absorbed explicitly")
        check(3*n+1 < 4*n, "analytic bound inducts in r")

        for r in ({3: 11, 4: 5, 5: 14}[q], rbase, rbase+9, rbase+40):
            k = r+shift
            n = (f*3**k-1)//2
            for h in (0, 1, 2, 6, 7, 10, 19, 53, 140):
                for w in (1, 5, 17):
                    p = (1 << h)*w
                    source, old = F(3)**a*p+b, 3**k*p+n
                    if source.denominator != 1:
                        continue
                    cs, sw = trace(b, h)
                    cn, cw = trace(n, h)
                    ss, qq = native(source, sw), native(old, cw)
                    check(ss == F(3)**(a+sw.count("O"))*w+cs,
                          "complete even-run source formula")
                    check(qq == 3**(k+cw.count("O"))*w+cn and qq >= ss > 0,
                          "positive all-mode protected checkpoint calibration")

    expected = {(mode, r) for mode in ("4.0", "4.1", "4.2") for r in range(5, 12)}
    check(len(data["exceptional_center_words"]) == 21
          and {(x["mode"], x["r"]) for x in data["exceptional_center_words"]} == expected,
          "all finite r exceptions retained")
    for item in data["exceptional_center_words"]:
        mode, r, word = item["mode"], item["r"], item["word"]
        check(mode in ("4.0", "4.1", "4.2") and 5 <= r <= 11, "exception domain")
        check(word == exceptional_word(mode, r), "retained exception word")
        a, b, shift, f = MODES[mode]
        k = r+shift
        ss, pp = b, F(f*3**k-1, 2)
        us = up = 0
        recent = []
        for h in range(len(word)+1):
            coeff = F(3)**(k+up)-F(3)**(a+us)
            check(coeff >= 0 and coeff+pp-ss >= 0, "exception all-prefix affine comparison")
            recent.append((ss, pp, k+up-a-us))
            if h < len(word):
                ss, so = step(ss)
                pp, po = step(pp)
                check(po == (word[h] == "O"), "exception old native word")
                us += so
                up += po
        check(recent[-1] == recent[-3] and ss in (1, 2) and pp in (1, 2),
              "exception final two-cycle proves all remaining h")

    item = data["twofold"]
    check(item == twofold(), "retained successive even-run switch")
    first_source = PHASE.source_word(5, 14)+"E"+trace(12, 104)[1]
    first_old = ("EOEEOOEOO"+"EEO"*5+"EEE"+"EOEE"+"O"*38+"E"
                 +trace(2568631, 104)[1])
    as_, bs = PHASE.affine(first_source)
    aj, bj = PHASE.affine(item["first_third"])
    check(81*aj == 3*as_ and bj-aj == 3*(bs-7*as_)-4,
          "third companion at first protected cut")
    for lift in (1, 3, 7):
        y = item["Y"]+(lift << 210)
        s = native(y-7, first_source)
        old = native(y-1, first_old)
        third = native(81*y-1, item["first_third"])
        check(third == 3*s-4 and old.denominator == 1 and int(old) % 2**36 == 0,
              "successive even-run native entry")
        ss = native(s, item["second_source"])
        vv = native(old, "E"*36)
        jj = native(third, item["second_third"])
        check(ss == vv+1 and jj == 6561*vv+1 and jj >= ss,
              "successive protected switch returns a bounded neighboring state")
    actual_a = PHASE.A0+PHASE.ASTEP*item["j"]
    check(pow(3, actual_a, 1 << 210) == item["Y"] and actual_a % 256 == 187,
          "successive switch has an actual original lift")

    for mult, sign, cyc in data["controls"]:
        for x, nxt in zip(cyc, cyc[1:]+cyc[:1]):
            check(((mult*x+sign)//2 if x % 2 else x//2) == nxt,
                  "complete native control cycle retains its mass")
        for n in (3, 7, 11, 15):
            check(((mult*n+sign)//2) % 2 == 0, "control fails plus-three OO guard")
