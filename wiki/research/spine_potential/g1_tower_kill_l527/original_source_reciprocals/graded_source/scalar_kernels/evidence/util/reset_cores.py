"""Exact complete-source reset-core reductions and primitive formulas."""
from fractions import Fraction as Q
from itertools import permutations
from math import gcd, lcm, log2
from pathlib import Path
import json

from flint import fmpz_mat, fmpq_mat

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
CHECKS = 0


def need(ok, message):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise ArithmeticError(message)


def v2(x):
    if not x:
        return None
    if isinstance(x, Q):
        return v2(x.numerator) - v2(x.denominator)
    return (abs(int(x)) & -abs(int(x))).bit_length() - 1


def primitive(a, b):
    den = lcm(a.denominator, b.denominator)
    aa, bb = int(a * den), int(b * den)
    g = gcd(aa, bb)
    if not g:
        return (0, 0)
    aa //= g
    bb //= g
    if aa < 0 or (not aa and bb < 0):
        aa, bb = -aa, -bb
    return aa, bb


def det(mat):
    n = len(mat)
    return Q(str(fmpq_mat([[str(x) for x in row] for row in mat]).det())) if n else Q(1)


def source(blocks, bound):
    cs = [0] * (bound + 1)
    resets = []
    E = O = 0
    for r, d in blocks:
        if O > bound:
            break
        cs[O] = (1 << E) * ((1 << r) - 1)
        resets.append(O)
        E += r
        O += d
    need(O > bound, 'source covers the entire requested window')
    return cs, resets


def residue(blocks, bits, p=3, eta=1):
    mod = 1 << bits
    q = 2 * pow(p, -1, mod) % mod
    E = O = total = 0
    for r, d in blocks:
        if E + O >= bits:
            break
        total += eta * (1 << E) * ((1 << r) - 1) * pow(q, O, mod)
        E += r
        O += d
    need(E + O >= bits, 'literal prefix certifies every requested source bit')
    return -total % mod


def polynomial(cs, I, J, p=3, eta=1):
    M = []
    a = b = 0
    for k, c in enumerate(cs):
        a = p * a + int(k == 0)
        b = p * b + eta * (1 << k) * c
        M.append((a, b))
    h0 = fmpz_mat([[M[i+j][1] for j in J] for i in I])
    h1 = fmpz_mat([[sum(M[i+j]) for j in J] for i in I])
    b = int(h0.det())
    a = int(h1.det()) - b
    h7 = fmpz_mat([[7*M[i+j][0]+M[i+j][1] for j in J] for i in I])
    need(int(h7.det()) == 7*a+b, 'full original determinant is affine')
    return (a, b), primitive(Q(a), Q(b))


def interval_core(cs, I, J, p=3, eta=1):
    """Right-to-left column differences and all cofactors, no reset omitted."""
    y = [eta*c*Q(2, p)**k for k, c in enumerate(cs)]
    S = []
    s = Q(0)
    for value in y:
        s += value
        S.append(s)
    D = [[S[i+J[j]]-S[i+J[j-1]] for j in range(1, len(J))] for i in I]
    u = [(-1)**i * det(D[:i]+D[i+1:]) for i in range(len(I))]
    a = sum(u)
    b = sum(w*S[i+J[0]] for w, i in zip(u, I))
    for j in range(len(J)-1):
        need(sum(u[i]*D[i][j] for i in range(len(I))) == 0,
             'cofactor annihilates complete interval columns')
    raw, prim = polynomial(cs, I, J, p, eta)
    scale = p**(sum(I)+sum(J))
    need((a*scale, b*scale) == raw, 'complete rational core equals the raw source polynomial')
    need(primitive(a,b) == prim, 'complete primitive normalization agrees')
    return y, S, D, u, (a,b), prim


def R(k):
    return k*(k+3)//2


def ramp_test(base, pinned=False):
    blocks = [(1,k+2) for k in range(200)]
    I = [R(base+i)-i for i in range(4)]
    J = [0,1,2*base+4,2*base+5]
    if pinned:
        I[0] = 0
        J = [0,1,8,9]
    cs, _ = source(blocks,max(I)+max(J))
    y,S,D,u,ab,prim = interval_core(cs,I,J)
    h = R(base+1)
    if pinned:
        d = base+4
        t = 2*Q(2,3)**d
        ca,cb = 1-t,(1-t)*S[h]+y[R(base+2)]
        scalar = -y[9]*y[R(base+1)]*y[R(base+2)]
        e = R(base+3)+2*base+8
        den_power = R(base+2)+1
        A0 = 3**d-2**(d+1)
        need(gcd(A0,2)==gcd(A0,3)==1,'pinned reset factor is a 2,3 unit')
    else:
        d = base+4
        t = 4*Q(2,3)**(2*d+1)
        ca,cb = 1-t,(1-t)*S[h]+y[R(base+2)]+y[R(base+3)]
        scalar = -y[R(base+1)]*y[R(base+2)]**2
        e = R(base+3)+3*base+14
        den_power = R(base+3)+2
        A0 = 3**(2*d+1)-2**(2*d+3)
        H = 3**d+2**(d+1)
        need(A0 % H == pow(2,2*d+2,H),'core resultant reduces to a power of two')
        need(gcd(A0,H)==1,'complete odd core content is one')
    need(ab==(scalar*ca,scalar*cb),'leaf elimination leaves exactly the stated two-row core')
    A,B = int(3**den_power*ca), int(3**den_power*cb)
    need(3**den_power*ca==A and 3**den_power*cb==B,'all core denominators are paid')
    need(gcd(A,B)==1,'fully cleared core is primitive')
    need(prim==(A,B),'core is the full primitive polynomial, not just a divisor')
    bits=e+80
    rho=residue(blocks,bits)
    val=(A*rho+B)%(1<<bits)
    need(val!=0 and v2(val)==e,'literal full source has the predicted exact valuation')
    need(A>0 and B>0,'original positive source cannot be a root')
    return dict(base=base,pinned=pinned,I=I,J=J,den_power=den_power,
                exact_v=e,gain=e-log2(A+B),a=str(A),b=str(B),
                core_rows=[[str(x) for x in row] for row in D],
                cofactor_support=[i for i,x in enumerate(u) if x])


def main():
    rows=[ramp_test(b) for b in range(4,31)]
    rows += [ramp_test(b,True) for b in range(6,31)]
    need(all((1<<r['exact_v'])<int(r['a'])+int(r['b']) for r in rows if r['base']>=10),
         'late complete core gains are negative by exact integer comparison')
    data=dict(checks=CHECKS,rows=rows)
    (HERE/'reset_cores.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(dict(checks=CHECKS,rows=len(rows))))
    for r in rows:
        if (r['base'],r['pinned']) in [(4,False),(10,False),(15,True),(30,False),(30,True)]:
            print(json.dumps(r))


if __name__=='__main__':
    main()
