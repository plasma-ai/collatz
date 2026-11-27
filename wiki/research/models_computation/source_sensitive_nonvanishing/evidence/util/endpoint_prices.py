"""First tests for reset renormalization, native transport and exact light price."""
from checks import require

from fractions import Fraction as F
import math

import filters


def reset():
    filters.full_reset()
    I=40
    d=[6+i+i.bit_count()%2 for i in range(I+1)]
    S=[0]
    for v in d:
        S.append(S[-1]+v)
    T=[S[i]+i+d[i]-6 for i in range(I+1)]
    E=[0]
    for i in range(I):
        E.append(3**d[i]*E[-1]+2**T[i])
    mod=2**T[I]
    M=-E[I]*pow(3**S[I],-1,mod)%mod or mod
    endpoints=[(3**S[i]*M+E[i])//2**T[i] for i in range(I+1)]
    us=[F(2**T[i]*endpoints[i],3**S[i]) for i in range(I+1)]
    for i in range(I):
        require(T[i + 1] - T[i] == d[i + 1] + 1, 'endpoint_prices: T[i + 1] - T[i] == d[i + 1] + 1')
        require(2 ** (d[i + 1] + 1) * endpoints[i + 1] == 3 ** d[i] * endpoints[i] + 1, 'endpoint_prices: 2 ** (d[i + 1] + 1) * endpoints[i + 1] == 3 ** d[i] * endpoints[i] + 1')
        require(us[i] == M + F(E[i], 3 ** S[i]), 'endpoint_prices: us[i] == M + F(E[i], 3 ** S[i])')
        require(us[i + 1] - us[i] == F(2 ** T[i], 3 ** S[i + 1]), 'endpoint_prices: us[i + 1] - us[i] == F(2 ** T[i], 3 ** S[i + 1])')
    # E_i is prime to 3. The proposed common-multiplier coordinates
    # have EXACT denominator 3^S_i, not just an upper-bound denominator.
    for i in range(1,I+1):
        require(us[i].denominator == 3 ** S[i], 'endpoint_prices: us[i].denominator == 3 ** S[i]')
        require(endpoints[i] % 2 and endpoints[i] % 3, 'endpoint_prices: endpoints[i] % 2 and endpoints[i] % 3')
    first_lambdas=[F(3**d[i],2**(d[i+1]+1)) for i in range(8)]
    require(len(set(first_lambdas)) > 1, 'endpoint_prices: len(set(first_lambdas)) > 1')
    return dict(M=str(M), I=I, S40=S[I], T40=T[I],
                all_40_whole_endpoints_odd_3free=True,
                expanded_terms40=I, primitive_content_all=1,
                endpoint40_bits=endpoints[I].bit_length(),
                endpoint40=str(endpoints[I]),
                normalized_denominator40="3^1040",
                normalized_denominator40_bits=(3**S[I]).bit_length(),
                first_multipliers=list(map(str,first_lambdas)))


def common_endpoint():
    X=512
    threshold=X.bit_length()-1
    incoming={}
    sources=[]
    for n in range(1,X):
        x=n
        odd=0
        deposit=0
        power3=1
        path=[]
        seen=set()
        for t in range(1000):
            if x<=1 or x in seen or power3<2**t:
                break
            require(2 ** t * x == power3 * n + deposit, 'endpoint_prices: 2 ** t * x == power3 * n + deposit')
            path.append(x)
            seen.add(x)
            if t>threshold and x<X:
                incoming.setdefault(x,[]).append(dict(n=n,t=t,odd=odd,
                    deposit=str(deposit),path=list(path)))
            if x%2:
                deposit=3*deposit+2**t
                power3*=3
                odd+=1
                x=(3*x+1)//2
            else:
                x//=2
        else:
            raise AssertionError('finite native test hit its explicit cap')
    candidates=[(z,rows) for z,rows in incoming.items()
                if len({r['n'] for r in rows})>=2]
    require(candidates, 'endpoint_prices: candidates')
    z,rows=max(candidates,key=lambda pair:len({r['n'] for r in pair[1]}))
    pair=rows[:2]
    require(pair[0]['n'] != pair[1]['n'], "endpoint_prices: pair[0]['n'] != pair[1]['n']")
    for row in pair:
        require(row['t'] > threshold, "endpoint_prices: row['t'] > threshold")
        require(len(row['path']) == len(set(row['path'])), "endpoint_prices: len(row['path']) == len(set(row['path']))")
        require(row['path'][-1] == z, "endpoint_prices: row['path'][-1] == z")
        require(2 ** row['t'] * z == 3 ** row['odd'] * row['n'] + int(row['deposit']), "endpoint_prices: 2 ** row['t'] * z == 3 ** row['odd'] * row['n'] + int(row['deposit'])")
    return dict(X=X,source_precision=threshold,common_endpoint=z,
                distinct_live_sources=len({r['n'] for r in rows}),
                exact_pair=pair,
                variable_single_step_multipliers=['1/2','3/2'],
                moment_bound_proved=False)


def light_floor():
    mass,N=127,140
    vectors=math.comb(N+mass+1,mass)
    # By no-carry injectivity, vectors <= mass*y_N+1, and
    # y_N+1 <= (243/128)^N*(y0+1).
    lower=F((vectors+mass-1)*128**N,mass*243**N)
    integer_min=(lower.numerator+lower.denominator-1)//lower.denominator-1
    # This is a conditional lower bound on any infinite ordinary source,
    # derived exactly. Logs below describe its size only.
    require(integer_min > 2 ** 126, 'endpoint_prices: integer_min > 2 ** 126')
    require(integer_min < 2 ** 127, 'endpoint_prices: integer_min < 2 ** 127')
    return dict(mass=mass,N=N,number_vectors=str(vectors),
                source_y0_at_least=str(integer_min),
                diagnostic_log2_y0_plus_1=math.log2(float(lower)))


def main():
    out = dict(reset=reset(), common_endpoint=common_endpoint(),
               light_floor=light_floor(), controls=filters.controls())
    endpoint = out['common_endpoint']
    require(endpoint['common_endpoint'] == 433 and endpoint['distinct_live_sources'] == 17,
            'the full finite native common-endpoint sample')
    require([(row['n'], row['t'], row['odd'], row['deposit'])
             for row in endpoint['exact_pair']] ==
            [(27, 50, 34, '37230753771858829'), (31, 47, 32, '3495706603449953')],
            'the two displayed complete native endpoint identities')
    require(out['light_floor']['source_y0_at_least'] ==
            '133638171050863207412629413687899246606',
            'the exact rounded bounded-mass source floor')
    return out
