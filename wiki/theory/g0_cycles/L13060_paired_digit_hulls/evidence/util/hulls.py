"""Exact finite first tests for the full digit-shift hulls of paired sets."""
from fractions import Fraction as Q

def unit_orbit(p,unit,seed_inv,k,valuation):
    modulus=p**k
    period=p**(k-valuation)
    u=pow(seed_inv,-1,modulus)
    step=pow(unit,-1,modulus)
    seen=set()
    for _ in range(period):
        if u in seen:
            raise ValueError('unit orbit repeated early')
        seen.add(u)
        u=u*step%modulus
    residue=pow(seed_inv,-1,p**valuation)
    expected=set(range(residue,modulus,p**valuation))
    if seen!=expected or u!=pow(seed_inv,-1,modulus):
        raise ValueError('unit orbit failed to cover the complete coset')
    # Deleting the fixed low digits gives every length-(k-valuation) word.
    if {v//p**valuation for v in seen}!=set(range(period)):
        raise ValueError('digit factors are not full')
    return {'p':p,'k':k,'period':period,'coset':residue,
            'factor_words':period}

def rational_seeds():
    rows=[]
    for n in range(17):
        forward=Q(16,9)**n/5
        backward=Q(9,16)**n/5
        z=forward
        for _ in range(n):
            z=Q(9,16)*z
        if z!=Q(1,5) or (27*z+1)/32!=z:
            raise ValueError('forward cylinder seed failed')
        z=backward
        for _ in range(n):
            z=Q(16,9)*z
        if z!=Q(1,5):
            raise ValueError('backward cylinder seed failed')
        # For a finite native forward cylinder 0^n1^2, the ordinary
        # least input has exactly 4n trailing binary zeroes.
        mass=4*n+10
        r=(2**(4*n)*pow(5*9**n,-1,2**mass))%2**mass
        if r<=0 or (r&-r).bit_length()-1!=4*n or r<2**(4*n):
            raise ValueError('ordinary root height charge failed')
        native = r
        for _ in range(n):
            if native % 16:
                raise ValueError('ordinary zero-block cylinder failed')
            native = 9*native//16
        for _ in range(2):
            if native % 32 != 13:
                raise ValueError('ordinary label-one tail failed')
            native = (27*native+1)//32
        rows.append({'n':n,'forward_seed':str(forward),'backward_seed':str(backward),
                     'ordinary_forward_cylinder_mass':mass,'least_input':r})
    return rows
