"""Separate exact arithmetic checker for arctic and natural matrix certificates.

Arctic: entries int or None (-inf).  Interpretation of word s1..sk is the
product M_{s1} ... M_{sk} (max-plus).  Modes:
  'top' : homogeneous (d+1)x(d+1), last row (-inf..,0); weakly monotone
          algebra on N x A^{d-1}; strict = row 0 (incl. absolute column) >>;
          weak = rows 0..d-1 >=; closure: M00>=0 or v0>=0.
  'ext' : d x d, no absolute part; M00 finite >= 0, entries >= 0 or -inf;
          strict = all entries >>; weak = all entries >=.
Natural: entries nonnegative ints; homogeneous (d+1)x(d+1) with last row
(0..0,1).  'top': strict = row 0 matrix part >= and v0 >, weak = rows
0..d-1 >=.  'ext': additionally M00>=1, strict = all rows >= and v0 >.
"""

def amul(A, B):
    n, K, m = (len(A), len(B), len(B[0]))
    C = [[None] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            best = None
            for k in range(K):
                a, b = (A[i][k], B[k][j])
                if a is None or b is None:
                    continue
                v = a + b
                if best is None or v > best:
                    best = v
            C[i][j] = best
    return C

def nmul(A, B):
    n, K, m = (len(A), len(B), len(B[0]))
    return [[sum((A[i][k] * B[k][j] for k in range(K))) for j in range(m)] for i in range(n)]

def a_ge(x, y):
    if y is None:
        return True
    return x is not None and x >= y

def a_gg(x, y):
    if y is None:
        return True
    return x is not None and x > y

def word_mat(interp, w, mul):
    P = interp[w[0]]
    for s in w[1:]:
        P = mul(P, interp[s])
    return P

def check_arctic(interp, rules, strict, mode):
    """Return (ok, list of strictly oriented rules among `strict`)."""
    syms = set()
    for l, r in rules:
        syms.update(l)
        syms.update(r)
    n = len(next(iter(interp.values())))
    d = n - 1 if mode == 'top' else n
    if mode not in ('top', 'ext') or d < 1:
        return (False, 'invalid interpretation mode or dimension')
    if any(rule not in rules for rule in strict):
        return (False, 'a strict target is absent from the weak rules')
    for s in syms:
        M = interp[s]
        if len(M) != n or any(len(row) != n for row in M):
            return (False, 'inconsistent matrix shape')
        if any(x is not None and (type(x) is not int or x < 0) for row in M for x in row):
            return (False, 'entry outside the nonnegative arctic domain')
        if mode == 'top':
            if M[d] != [None] * d + [0]:
                return (False, 'bad homogeneous row %r' % (s,))
            if not (M[0][0] is not None and M[0][0] >= 0 or (M[0][d] is not None and M[0][d] >= 0)):
                return (False, 'closure %r' % (s,))
        else:
            if M[0][0] is None or M[0][0] < 0:
                return (False, 'M00 %r' % (s,))
            for row in M:
                for x in row:
                    if x is not None and x < 0:
                        return (False, 'neg entry %r' % (s,))
    rows = range(d)
    for l, r in rules:
        Pl, Pr = (word_mat(interp, l, amul), word_mat(interp, r, amul))
        for i in rows:
            for j in range(n):
                if not a_ge(Pl[i][j], Pr[i][j]):
                    return (False, ('weak fails', l, r, i, j))
    done = []
    for l, r in strict:
        Pl, Pr = (word_mat(interp, l, amul), word_mat(interp, r, amul))
        srows = [0] if mode == 'top' else range(n)
        if all((a_gg(Pl[i][j], Pr[i][j]) for i in srows for j in range(n))):
            done.append((l, r))
    return (True, done)

def check_natural(interp, rules, strict, mode):
    syms = set()
    for l, r in rules:
        syms.update(l)
        syms.update(r)
    n = len(next(iter(interp.values())))
    d = n - 1
    if mode not in ('top', 'ext') or d < 1:
        return (False, 'invalid interpretation mode or dimension')
    if any(rule not in rules for rule in strict):
        return (False, 'a strict target is absent from the weak rules')
    for s in syms:
        M = interp[s]
        if len(M) != n or any(len(row) != n for row in M):
            return (False, 'inconsistent matrix shape')
        if any(type(x) is not int or x < 0 for row in M for x in row):
            return (False, 'entry outside the nonnegative integer domain')
        if M[d] != [0] * d + [1]:
            return (False, 'bad homogeneous row %r' % (s,))
        if any((x < 0 for row in M for x in row)):
            return (False, 'negative %r' % (s,))
        if mode == 'ext' and M[0][0] < 1:
            return (False, 'M00 %r' % (s,))
    for l, r in rules:
        Pl, Pr = (word_mat(interp, l, nmul), word_mat(interp, r, nmul))
        for i in range(d):
            for j in range(n):
                if Pl[i][j] < Pr[i][j]:
                    return (False, ('weak fails', l, r, i, j))
    done = []
    for l, r in strict:
        Pl, Pr = (word_mat(interp, l, nmul), word_mat(interp, r, nmul))
        if Pl[0][d] > Pr[0][d]:
            done.append((l, r))
    return (True, done)
