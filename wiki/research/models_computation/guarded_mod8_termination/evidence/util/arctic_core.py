"""Order-encoded max-plus gates extracted from the calibrated producer.

The only gate-layer correction is explicitly emitting the TRUE unit clause.
The first producer simplified its own unit away; other constants were already
simplified symbolically. This fixes decoder ambiguity, not projected SAT status.
"""
NEG = None

class CNF:

    def __init__(self, body):
        self.n = 1
        self.nclauses = 1
        self.TRUE = 1
        self.body = body
        self.fh = body.open('w', buffering=1 << 20)
        self.fh.write('1 0\n')

    def new(self):
        self.n += 1
        return self.n

    def add(self, clause):
        if self.TRUE in clause:
            return
        clean = [v for v in clause if v != -self.TRUE]
        self.fh.write(' '.join(map(str, clean)) + ' 0\n')
        self.nclauses += 1

    def finish(self, path):
        self.fh.close()
        with path.open('w') as out:
            out.write('p cnf %d %d\n' % (self.n, self.nclauses))
            with self.body.open() as inp:
                while (chunk := inp.read(1 << 20)):
                    out.write(chunk)
        self.body.unlink()

class AVal:
    """Arctic value in order encoding.  ge: dict k -> literal for k in lo..hi."""
    __slots__ = ('lo', 'hi', 'ge')

    def __init__(self, lo, hi, ge):
        self.lo, self.hi, self.ge = (lo, hi, ge)

    def fin(self, cnf):
        if self.lo is None:
            return -cnf.TRUE
        return self.ge[self.lo]

    def at(self, cnf, k):
        """literal for X >= k (X finite and >= k)."""
        if self.lo is None:
            return -cnf.TRUE
        if k <= self.lo:
            return self.ge[self.lo]
        if k > self.hi:
            return -cnf.TRUE
        return self.ge[k]

def a_neginf():
    return AVal(None, None, None)

def a_const(cnf, c):
    if c is NEG:
        return a_neginf()
    return AVal(c, c, {c: cnf.TRUE})

def a_var(cnf, lo, hi):
    ge = {k: cnf.new() for k in range(lo, hi + 1)}
    for k in range(lo, hi):
        cnf.add([-ge[k + 1], ge[k]])
    return AVal(lo, hi, ge)

def a_plus(cnf, X, Y):
    if X.lo is None or Y.lo is None:
        return a_neginf()
    lo, hi = (X.lo + Y.lo, X.hi + Y.hi)
    if X.lo == X.hi and X.ge[X.lo] == cnf.TRUE:
        c = X.lo
        return AVal(Y.lo + c, Y.hi + c, {k + c: v for k, v in Y.ge.items()})
    if Y.lo == Y.hi and Y.ge[Y.lo] == cnf.TRUE:
        c = Y.lo
        return AVal(X.lo + c, X.hi + c, {k + c: v for k, v in X.ge.items()})
    Z = a_var(cnf, lo, hi)
    fz, fx, fy = (Z.ge[lo], X.ge[X.lo], Y.ge[Y.lo])
    cnf.add([-fz, fx])
    cnf.add([-fz, fy])
    cnf.add([-fx, -fy, fz])
    for i in range(X.lo, X.hi + 1):
        for j in range(Y.lo, Y.hi + 1):
            if i + j > lo:
                cnf.add([-X.ge[i], -Y.ge[j], Z.ge[i + j]])
    for k in range(lo + 1, hi + 1):
        for i in range(X.lo, X.hi + 1):
            xi1 = X.at(cnf, i + 1)
            yk = Y.at(cnf, k - i) if k - i > Y.lo else None
            if yk is None:
                continue
            cnf.add([-Z.ge[k], xi1, yk])
    return Z

def a_max(cnf, vals):
    vals = [v for v in vals if v.lo is not None]
    if not vals:
        return a_neginf()
    if len(vals) == 1:
        return vals[0]
    lo = min((v.lo for v in vals))
    hi = max((v.hi for v in vals))
    Z = a_var(cnf, lo, hi)
    for k in range(lo, hi + 1):
        lits = [v.at(cnf, k) for v in vals]
        lits = [l for l in lits if l != -cnf.TRUE]
        cnf.add([-Z.ge[k]] + lits)
        for l in lits:
            cnf.add([-l, Z.ge[k]])
    return Z

def a_ge(cnf, X, Y):
    """X >= Y."""
    if Y.lo is None:
        return
    for k in range(Y.lo, Y.hi + 1):
        cnf.add([-Y.ge[k], X.at(cnf, k)])

def a_gg(cnf, X, Y, sel=None):
    """X >> Y : X > Y or both -inf (under selector sel)."""
    if Y.lo is None:
        return
    pre = [] if sel is None or sel == cnf.TRUE else [-sel]
    for k in range(Y.lo, Y.hi + 1):
        cnf.add(pre + [-Y.ge[k], X.at(cnf, k + 1)])

def mat_mul(cnf, A, B):
    n = len(A)
    m = len(B[0])
    K = len(B)
    C = [[None] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            C[i][j] = a_max(cnf, [a_plus(cnf, A[i][k], B[k][j]) for k in range(K)])
    return C
