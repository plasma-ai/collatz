"""Exact extra block maps and positive endpoint nonvanishing fixtures."""


def need(ok, detail):
    if not ok:
        raise ValueError(detail)


def verify():
    rows = (("110", 9, 5, 8, 3), ("101", 9, 7, 8, 1),
            ("11110111000", 2187, 2363, 2048, 2031),
            ("11110110100", 2187, 2491, 2048, 1647))
    for word, ep, eb, eq, er in rows:
        p, b = 1, 0
        for k, letter in enumerate(word):
            if letter == "1":
                p, b = 3*p, 3*b+2**k
        q = 2**len(word)
        residue = -b*pow(p, -1, q) % q
        need((p, b, q, residue) == (ep, eb, eq, er), word)
        x = residue
        for letter in word:
            need(x % 2 == int(letter), "literal parity "+word)
            x = (3*x+1)//2 if x % 2 else x//2
        need(q*x == p*residue+b, "affine row "+word)
    for core in (435751407691717, 6462865726873):
        rem = core
        for prime in (2, 3):
            while rem % prime == 0:
                rem //= prime
        need(rem > 1, "run core has a prime factor outside two and three")
    v = 389961010600340513669297705657816
    zeta = 14038596381612258492094717403681372
    need(36*v-5 == zeta-1, "fixture coordinates")
    z = 115*v-9
    need(z == 44845516219039159071969236150648831, "interior z")
    for seed, e in ((173654016, 0), (z, 1)):
        need(seed % 115 == 106 and seed % 128 == (-e) % 128, "ordinary cylinder")
        numerator = 243*seed+115*e
        need(numerator % 128 == 0, "integer endpoint")
        difference = numerator//128-seed
        need(difference > 0 and 128*difference == 115*(seed+e), "positive difference")
    need((243*z+115)//128-z == 40290893478042994478722360604098560, "fixture difference")
    gamma = [-21884509439,-10950369203,-1940841847,12838803096,
             46344884148,8292690286,26805459550,9230180655,
             -39356694626,-23297673840,103093708,36239570644,
             -14015085231]
    bits = tuple(map(int, "111100000010110001"))
    values = [v]
    for e in bits:
        numerator = 243*values[-1]-9+e
        need(numerator % 128 == 0, "L4292 ordinary path")
        values.append(numerator//128)
    t = -35848908916
    need(all(sum(c*bits[j+i] for i,c in enumerate(gamma)) == t for j in range(6)), "constant columns")
    slope = sum(c*243**i*128**(12-i) for i,c in enumerate(gamma))
    need(slope == 1, "nonzero symbolic slope")
    evaluated = 115*sum(c*values[i] for i,c in enumerate(gamma))+t-9*sum(gamma)
    need(evaluated == 0, "zero evaluated relation remains zero")
