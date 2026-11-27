"""Symbolic, exact convergent completions of finite complete-word prefixes.

The constructed source involves 2**k with a huge exponent. It is retained
symbolically and checked by modular arithmetic, never expanded or iterated.
This proves finite realization only; its source varies with the prefix.
"""
from checks import require, OUT, BASE, ROOT
from pathlib import Path
import json
import math
from sharp_tolls import build

HERE=Path(__file__).resolve().parent


def discrete_log_two_mod_three(u,n):
    """Unique exponent modulo 2*3**(n-1), by one ternary digit per lift."""
    require(n>=1 and u%3, 'n >= 1 and u % 3')
    exponent=0 if u%3==1 else 1
    modulus=3
    order=2
    require(pow(2,exponent,modulus)==u%modulus, 'pow(2, exponent, modulus) == u % modulus')
    for _ in range(1,n):
        modulus*=3
        hits=[exponent+t*order for t in range(3)
              if pow(2,exponent+t*order,modulus)==u%modulus]
        require(len(hits)==1, 'len(hits) == 1')
        exponent=hits[0]
        order*=3
    require(order==2*3**(n-1) and pow(2,exponent,3**n)==u%3**n, 'order == 2 * 3 ** (n - 1) and pow(2, exponent, 3 ** n) == u % 3 ** n')
    return exponent,order


def complete(name,N,S,T,d0,dn):
    require(T&1 and min(N,S,d0,dn)>=1, 'T & 1 and min(N, S, d0, dn) >= 1')
    q=3**(S+dn)
    rhs=3**dn*T-(1 << N)
    require(rhs%3, 'rhs % 3')
    e,period=discrete_log_two_mod_three(rhs,S+dn)
    k=(e-N)%period
    lower=(3**dn*T).bit_length()+N+1
    if k<lower:
        k+=((lower-k+period-1)//period)*period
    require(k>=lower and k%2==1, 'k >= lower and k % 2 == 1')
    require((pow(2,N+k,q)+(1 << N)-3**dn*T)%q==0, '(pow(2, N + k, q) + (1 << N) - 3 ** dn * T) % q == 0')
    require((pow(2,k,3**dn)+1)%(3**dn)==0, '(pow(2, k, 3 ** dn) + 1) % 3 ** dn == 0')
    # M=(2^N*(2^k+1)-3^dn*T)/3^(S+dn)>0 is an odd integer.
    # m_end=(2^k+1)/3^dn is odd. At x_end=2^dn*m_end-1,
    # dn odd steps yield exactly 2^k; k even steps then reach 1.
    row=dict(name=name,N=N,S=S,T=T,d0=d0,dn=dn,k=str(k),
             exponent_period=str(period),modulus_power=S+dn,
             source_formula='(2^N*(2^k+1)-3^dn*T)/3^(S+dn)',
             terminal_bank_formula='(2^k+1)/3^dn',
             original_integer_formula='2^d0*M-1',
             terminal_pd=True,source_positive_odd=True,
             source_lower_log2=k+N-1-(3**(S+dn)).bit_length())
    # Small instance: expand it and replay every step independently.
    if k<10000:
        mend=(2**k+1)//3**dn
        M=((mend << N)-T)//3**S
        require(M>0 and M&1 and (M*3**S+T)==(mend << N), 'M > 0 and M & 1 and (M * 3 ** S + T == mend << N)')
        xend=(mend << dn)-1
        x=xend
        for _ in range(dn):
            require(x&1, 'x & 1')
            x=(3*x+1)//2
        require(x==(1 << k), 'x == 1 << k')
        x >>= k
        require(x==1, 'x == 1')
        row.update(M=M,terminal_bank=mend,terminal_integer=xend)
    return row


def main():
    # The admitted seed-seven raw clock, with a different convergent realizer.
    rows=[complete('seven_clock',2,3,1,3,1)]
    for count in (1,2,4,8):
        z=build(count)
        rows.append(complete(f'greedy_pd_prefix_{count}',z['N'],z['S'],
                             z['prefix_toll'],z['d0'],z['edges'][-1]['dn']))
    (OUT / 'pd_completion.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(json.dumps([dict(name=z['name'],N=z['N'],S=z['S'],dn=z['dn'],
                          exponent_bits=int(z['k']).bit_length(),
                          expanded_small_instance='M' in z) for z in rows],indent=2))


if __name__=='__main__':
    main()
