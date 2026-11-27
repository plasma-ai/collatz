"""A fixed-context expanding ordinary edge."""

def check_pure_expansion():
    """Exact increasing native edge in one fixed lifted context."""
    r,h,n,nn=3659,5184,52,66
    if r%64 != 11 or r%81 != 14:
        raise ValueError('wrong least context representative')
    if (64*r-81*r-5) != -12*h:
        raise ValueError('wrong context forcing')
    if 64*(r+h*nn) != 81*(r+h*n)+5:
        raise ValueError('not a native expansion edge')
    if not 0<n<nn:
        raise ValueError('not an increasing lift')
    return {'lift': [n,nn], 'states': [r+h*n,r+h*nn]}
