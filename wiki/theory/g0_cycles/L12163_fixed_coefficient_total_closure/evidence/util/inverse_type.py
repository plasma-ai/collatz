"""First-hit excess test with exact reduced rational arithmetic."""
M = 3**21

def minus_one(a, d=M, cap=14):
    """Exact first hit, or death when accumulated excess exceeds cap."""
    o = c = 0
    while a != -d:
        if a >= 0 or a % 2 == 0:
            return None
        u = 3*a+d
        if u == 0:
            return None
        k = (u & -u).bit_length()-1
        o += 1
        c += k
        if c-o > cap:
            return None
        a = u >> k
        if d % 3 == 0 and a % 3 == 0:
            a //= 3
            d //= 3
    return o, c
