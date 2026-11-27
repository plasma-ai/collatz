def cylinder_survivors(bits, a=81, c=65):
    """Return mixed-depth cylinders with six-bit lookahead; this is not a census at one uniform modulus."""
    live = [(r, 6) for r in range(64)]
    finished = []
    while live:
        nxt = []
        for r, m in live:
            A = r
            e = 0
            num_a, num_c, den = (1, 0, 1)
            ok = True
            while True:
                if e >= bits:
                    break
                need = e + 6
                if need > m:
                    ok = None
                    break
                top = (num_a * A + num_c) // den
                if top % 2 == 0:
                    num_a, num_c, den = (num_a, num_c, den * 2)
                    e += 1
                    continue
                if (a * top + c) % 64 == 0:
                    num_a, num_c, den = (a * num_a, a * num_c + c * den, den * 64)
                    e += 6
                    continue
                ok = False
                break
            if ok is None:
                for b in range(2 ** (e + 6 - m)):
                    nxt.append((r + b * 2 ** m, e + 6))
            elif ok:
                finished.append((r, m))
        live = nxt
    return finished
