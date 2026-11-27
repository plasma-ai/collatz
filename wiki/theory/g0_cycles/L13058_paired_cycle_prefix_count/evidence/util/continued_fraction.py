"""Certify continued fractions of log(3)/log(2) by integer enclosures."""

def log_bounds(b, bits):
    # log((b+1)/(b-1)) = 2 sum b^(-2j-1)/(2j+1).
    # Flooring each scaled summand loses <1; tail <1 scaled unit.
    scale = 1 << bits
    n = bits//(3 if b==3 else 2)+2
    power = b
    lower = 0
    for j in range(n):
        lower += 2*(scale//((2*j+1)*power))
        power *= b*b
    # Tail <= 2*b^2/((2n+1)*(b^2-1)*b^(2n+1)).
    if 2*b*b*scale >= (2*n+1)*(b*b-1)*power:
        raise ValueError('tail bound was not below one unit')
    return lower, lower+2*n+1

def certify(bits=12288, terms=3000):
    l2,h2=log_bounds(3,bits)
    l3,h3=log_bounds(2,bits)
    # Keep each endpoint as numerator/denominator, no floating arithmetic.
    lo=(l3,h2)
    hi=(h3,l2)
    cf=[]
    while len(cf)<terms:
        a=lo[0]//lo[1]
        b=hi[0]//hi[1]
        if a!=b:
            break
        cf.append(a)
        ln=lo[0]-a*lo[1]
        hn=hi[0]-a*hi[1]
        if not ln or not hn:
            raise ValueError('rational endpoint hit an integer')
        lo,hi=(hi[1],hn),(lo[1],ln)
    pm,p=0,1
    qm,q=1,0
    qs=[]
    for a in cf:
        pm,p=p,a*p+pm
        qm,q=q,a*q+qm
        qs.append(q)
    return {'bits':bits,'certified_terms':len(cf),'cf':cf,
            'ln2_scaled_bounds':[str(l2),str(h2)],
            'ln3_scaled_bounds':[str(l3),str(h3)],
            'cutoff_q':str(q),'cutoff_q_bits':q.bit_length(),
            'largest_partial_quotient':max(cf[1:]),
            'denominators':[str(t) for t in qs]}
