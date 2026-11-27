"""Exact finite period exclusion from simultaneous local ordinary residues."""
from fractions import Fraction as F
from support import need

M=3**21
G=1004872583
R=1398020


def log_bounds(z,terms=160):
    total=F(0);power=z
    for j in range(terms):
        total+=2*power/(2*j+1)
        power*=z*z
    return total,total+2*power/((2*terms+1)*(1-z*z))


def simplest(lo,hi):
    a,b,c,d=0,1,1,0
    steps=[]
    while True:
        p,q=a+c,b+d
        v=F(p,q)
        if lo<v<hi:
            return p,q,(a,b,c,d),steps
        if v<=lo:
            num=lo.numerator*b-lo.denominator*a
            den=lo.denominator*c-lo.numerator*d
            k=num//den
            if k<1:raise ArithmeticError('Bad lower jump')
            a+=k*c;b+=k*d
            steps.append(('lower',k))
        else:
            num=hi.denominator*c-hi.numerator*d
            den=hi.numerator*b-hi.denominator*a
            k=num//den
            if k<1:raise ArithmeticError('Bad upper jump')
            c+=k*a;d+=k*b
            steps.append(('upper',k))
        if c*b-a*d!=1:raise ArithmeticError('Lost Farey adjacency')


def run():
    ln2=log_bounds(F(1,3));ln3=log_bounds(F(1,2))
    c=(40*ln2[0]-25*ln3[1],40*ln2[1]-25*ln3[0])
    d=(ln3[0]-ln2[1],ln3[1]-ln2[0])
    floor = local_floors()
    C = F(floor['best']['correction'])
    need(floor['best']['label'] == 0 and floor['best']['N'] == 352458560075647498787, 'Exact maximizing CRT floor')
    need(C == F(G,3686841027812067236235534064761), 'Exact global correction bound')
    lo=(c[0]-C)/(R*d[1]);hi=c[1]/(R*d[0])
    k,J,adj,steps=simplest(lo,hi)
    a,b,cc,dd=adj
    if not F(a,b)<lo or not F(cc,dd)>hi:
        raise ArithmeticError('Interval not strictly between final neighbors')
    if b+dd!=J:raise ArithmeticError('Minimum denominator')
    # The displayed fraction lies even in the narrower interval, so this is
    # the exact first rational candidate for this product estimate.
    inner_lo=(c[1]-C)/(R*d[0]);inner_hi=c[0]/(R*d[1])
    if not inner_lo<F(k,J)<inner_hi:raise ArithmeticError('First candidate unresolved')
    out=dict(correction=str(C),k=k,J=J,odd_lower_bound=J if J%2 else J+1,neighbors=adj,steps=steps,
             lower_error=str(c[0]-R*d[1]*F(k,J)),upper_error=str(c[1]-R*d[0]*F(k,J)))
    need((k,J) == (21844390,47518826196561), 'First rational candidate')
    need(adj == (17872899,38879510080606,3971491,8639316115955), 'Certified adjacent fractions')
    out['floors'] = floor
    return out


def local_floors():
    inv_res=16*pow(251,-1,M)%M
    rows=[]
    for l in range(64):
        b=2**(36+l)
        n=2**l*(-G*pow(3,-21-l,b))%b
        N=n+b*((inv_res-n)*pow(b,-1,M)%M)
        need(N>0 and N%M==inv_res and (N&-N)==2**l,'CRT floor')
        need((3**(21+l)*N+2**l*G)%b==0,'Forward floor')
        correction=F(G*2**l,3**(21+l)*N)
        rows.append(dict(label=l,N=N,correction=str(correction)))
    best=max(rows,key=lambda x:F(x['correction']))
    need(F(G,M*3**64)<F(best['correction']),'Unbounded-label floor tail')
    return dict(best=best,rows=rows)
