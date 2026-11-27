"""Two literal inverse rows with a prescribed exponent total."""

def complete(x,total,m):
    amin,order,cap=(2,2,10) if m==3 else (3,4,28)
    if x<=0 or x%2==0 or x%m==0 or total<cap:
        raise ValueError('inverse completion domain')
    base=next(e for e in range(amin,amin+order) if ((x<<e)-1)%m==0)
    for k in range(m):
        e=base+k*order
        z=((x<<e)-1)//m
        f=total-e
        if f>=amin and z%m and ((z<<f)-1)%m==0:
            b=((z<<f)-1)//m
            if min(z,b)<=0 or min(z%2,b%2)!=1:
                raise ValueError('positive odd completion')
            if 2**e*x!=m*z+1 or 2**f*z!=m*b+1 or e+f!=total:
                raise ValueError('literal completion')
            return e,f,z,b
    raise ValueError('completion theorem failed')
