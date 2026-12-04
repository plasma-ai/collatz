"""Exact construction tests for the two newly required survivor targets.

No infinite ordinary-integer exclusion or Z-number converse is asserted.
Derives native words/residues and both directions of integer coordinates.
"""
from .common import need


def word(x, length):
    out = []
    for _ in range(length):
        out.append(str(x % 2))
        x = (3*x+1)//2 if x % 2 else x//2
    return "".join(out), x


def affine(bits):
    o, c = 0, 0
    for t, b in enumerate(map(int, bits)):
        if b:
            o += 1
            c = 3*c+(1 << t)
    return 3**o, c, 1 << len(bits)


def run():
    targets = (
        ("GE_9_8", ("110", "101"), 2, 5, 1, 1),
        ("GE_2187_2048", ("11110111000", "11110110100"), 128, 17, 7, 111),
    )
    out = {}
    for name, words, scale, shift, common_length, common_residue in targets:
        rows = []
        p, _, q = affine(words[0])
        allowed = (0, (-pow(p, -1, q)) % q)
        for carry_digit, bits in enumerate(words):
            a, c, h = affine(bits)
            need((a, h) == (p, q), "same exact block multiplier")
            r = (-c*pow(p, -1, q)) % q
            natives = [x for x in range(q) if word(x, len(bits))[0] == bits]
            need(natives == [r], "unique native source residue by complete enumeration")
            need(c == (p-q)*shift+scale*carry_digit, "coordinate affine identity")
            need(r % scale == common_residue, "common-prefix integer lattice")
            checks = 0
            for t in range(1, 65):
                u = allowed[carry_digit]+q*t
                x = scale*u-shift
                need(x > 0, "positive original for every checked coordinate")
                w, y = word(x, len(bits))
                need(w == bits, "stopped-map branch gives every native source letter")
                up = (p*u+q-1)//q
                need(q*up-p*u == carry_digit, "exact ceiling remainder")
                need(y == scale*up-shift, "integer endpoint and physical block clock")
                need(up > u and y*q > p*x, "positive strict block expansion")
                checks += 1
            rows.append(dict(word=bits, multiplier_numerator=p, additive_constant=c,
                             denominator=q, source_residue=r,
                             u_residue=allowed[carry_digit], ceil_digit=carry_digit,
                             exact_positive_tests=checks))
        common = words[0][:common_length]
        need(all(w[:common_length] == common for w in words), "common native prefix")
        need([x for x in range(scale) if word(x, common_length)[0] == common]
             == [common_residue], "entry lattice forced by the common prefix")
        # Independent scan proves the finite continuing-coordinate condition in
        # both directions; x needs only this one block and the entry lattice next.
        for u in range(1, 3*q):
            x = scale*u-shift
            if x <= 0:
                continue
            w, y = word(x, len(words[0]))
            native_cont = w in words and (y+shift) % scale == 0
            need(native_cont == (u % q in allowed), "both directions of continued native domain")
        out[name] = dict(rows=rows, positive_coordinate=f"x={scale}*u-{shift}",
                         common_prefix=common, common_source_residue=common_residue,
                         common_modulus=scale, stopped_ceiling_residues=allowed,
                         status="ordinary positive infinite survivor exclusion remains open")
    return out
