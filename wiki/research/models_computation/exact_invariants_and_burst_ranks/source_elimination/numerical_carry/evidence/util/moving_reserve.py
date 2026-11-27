"""First test of the moving reserve at first E length4.

This computes an exact finite upper bound on d, but does not decide every
remaining d or every first E length. It is not a full two-block exclusion.
"""
from .common import write_result
from .full_normal_form import N,need,raw_val

def run():
    # For r=4, a=v3(15)=1. The post-crossing valuation is zero.
    z=raw_val(8,-5)
    need(z==0,'no post-crossing first odd run at r=4')
    # The only genuine first run is u=1. Then Q=11,
    # d=v3(11*2**s-1), m=1+d, y_d=3**d*2**(N+4-d)-11.
    precision=N.bit_length()+16
    mod=3**precision
    a=1;M=2;p=3;z=22;g=4
    checkpoints=[]
    for d in range(1,precision+1):
        need((z-1)%p==0 and 1<=a<=M,'least-positive reserve exponent')
        if a>=N:
            need((11*pow(2,a,p)-1)%p==0,'direct replay of closing reserve exponent')
            closed={'d':d,'least_s':str(a),'least_s_bits':a.bit_length()}
            break
        if d<=8 or d%500==0:checkpoints.append({'d':d,'least_s':str(a) if d<=8 else None,'bits':a.bit_length()})
        nextp=3*p
        ts=[t for t in range(3) if ((z%nextp)*pow(g,t,nextp)-1)%nextp==0]
        need(len(ts)==1,'unique next reserve digit')
        t=ts[0];a+=t*M
        z=z*pow(g,t,mod)%mod;g=pow(g,3,mod);M*=3;p=nextp
    else:raise RuntimeError('precision cap has not excluded larger reserves')
    result={'r':4,'u':1,'post_crossing_extra_valuation':0,
            'Q':11,'d_formula':'v3(11*2**s-1)',
            'intermediate':'3**d*2**(N+4-d)-11',
            'closed':closed,'remaining_d':[0,closed['d']-1],
            'checkpoints':checkpoints,
            'scope':'every payer needs s<v<N, so d>=closed.d is impossible; smaller d remain coupled to the terminal payment test'}
    write_result('moving_reserve', result)
    return result
