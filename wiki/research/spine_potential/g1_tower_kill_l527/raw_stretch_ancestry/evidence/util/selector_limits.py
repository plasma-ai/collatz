"""Exact limits of ternary-head coverage and a zero-one lifting shortcut."""
from flint import fmpz_mat, nmod_mat
from .selector_forms import support
from .selector_core import need, pair, coeff_unit, kernel



def v3(a):
    need(a != 0, 'valuation input is nonzero')
    v = 0
    while a % 3 == 0:
        a //= 3
        v += 1
    return v


def run(q):
    records = []
    primitive_support = []
    S = E = 0
    for i in range(300):
        d = (i+4)**2
        dn = (i+5)**2
        p = 1
        h = 0
        while 3*p <= i+1:
            p *= 3
            h += 1
        r = 2*p
        need(r <= 2*(i+1), 'subquadratic even block')
        delta = 3*(dn-d)-2*(d+r)
        need(delta < 0, 'strictly decreasing anchor scores')
        need(3*dn > 2*r, 'every even position covered by next anchor')
        threshold = (2*(d+r)-3*(dn-d))//5
        need(d-threshold >= (3*d-2*r+3*(dn-d))//5,
             'all pd depths have the stated growing lower bound')
        valuation = v3((1 << r)-1)
        need(valuation == h+1, 'exact increasing Mersenne ternary valuation')
        if valuation == 1:
            primitive_support.append(S)
        if i in (0,1,2,7,8,25,26,79,80,242,299):
            records.append({'i':i,'d':d,'r':r,'S':S,'E':E,
                            'v3_c':valuation,'minimum_pd_depth':d-threshold})
        E += r
        S += dn
    need(primitive_support == [0,25], 'only two primitive ternary coefficients survive')
    cc = [0]*100
    cc[0] = cc[25] = 1
    rank = nmod_mat([[cc[1+i+j] for j in range(40)] for i in range(40)],3).rank()
    need(rank == 25, 'primitive polynomial Hankel rank limit')

    # A genuine 3-by-3 minor of the literal expanded n=64,m=51,L=8 matrix.
    pos = support(115)
    points = {(s,i) for i,s in enumerate(pos)}
    columns = [(pos[i],i) for i in (5,6,7)]
    rows = [(columns[i][0]+columns[j][0],columns[i][1]+columns[j][1])
            for i,j in ((0,1),(0,2),(1,2))]
    minor = [[int((x-j,e-a) in points) for j,a in columns] for x,e in rows]
    need(all(65 <= k <= 115 and 0 <= ell <= 18 for k,ell in rows), 'actual expanded rows')
    need(all(0 <= j <= 64 and 0 <= a <= 8 for j,a in columns), 'actual expanded columns')
    determinant = int(fmpz_mat(minor).det())
    need(determinant == -2, 'literal zero-one matrix is not totally unimodular')
    # Binary expansion makes the nonliteral rational-value control zero-one,
    # but does not make its cumulative staircase a monomial.
    unit0=47
    u0=[int(bool(unit0&(1<<j))) for j in range(unit0.bit_length())]
    b1=[0]*(len(u0)+1)
    b1[0]=1
    for j,v in enumerate(u0):
        b1[j]-=v
        b1[j+1]+=v
    need(b1==[0,0,0,0,1,-1,1], 'control staircase polynomial')
    need(sum(v*(1<<j) for j,v in enumerate(b1))==48, 'control binary staircase value')
    c=coeff_unit(lambda i:4+i+(i.bit_count()%2),115)
    prices=[]
    for multiplier in (3,5):
        A,B=pair(c,q,multiplier)
        prices.append({'multiplier':multiplier,'contact_at_least':116,
                       'pair_l1_bits':(abs(A)+abs(B)).bit_length(),
                       'precision_minus_bits':116-(abs(A)+abs(B)).bit_length()})
    # Rational native and signed cycles have no leading-unit kernel direction.
    cycles=[]
    for label,gap,C in [('native',1,3),('negative_three',2,-9)]:
        c=[0]*40
        for k in range(0,40,gap):c[k]=1<<(k//gap)
        _,qs=kernel(c,16,12)
        for q in qs:
            A,B=pair(c,q)
            need(A+C*B==0,'rational control retains its actual root')
            need(sum(q[j]*c[16-j] for j in range(17))%3==0,'no ternary head escape for cycle')
        cycles.append({'case':label,'C':C,'root_vectors':len(qs)})
    out = {'profile': records, 'primitive_support_mod3': primitive_support,
           'hankel_n40_rank': rank, 'minor_rows': rows, 'minor_columns': columns,
           'minor': minor, 'minor_determinant': determinant,
           'binary_control_first_staircase':b1,'native_five_prices':prices,'cycles':cycles}
    return out
