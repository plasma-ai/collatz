"""Compress discovered waypoint paths to complete native source/final certificates."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
from terminal_panel import require, affine
from terminal_transport import replay


def guard(word, odd_den=1):
    a,b,d=1,-odd_den,odd_den
    mod=1;r=0
    for c in word:
        rr=((int(c=='O')*d-b)*pow(a,-1,2*mod))%(2*mod)
        require(rr%mod==r,'binary guard consistency')
        r=rr;mod*=2
        if c=='O':a,b=3*a,3*b+d
        d*=2
    return r,mod


def exponent_lift(residue,bits):
    k=1
    for b in range(4,bits+1):
        if pow(3,k,2**b)!=residue%2**b:k+=2**(b-3)
        require(pow(3,k,2**b)==residue%2**b,'ordinary power guard lift')
    return k,2**(bits-2)


def main():
    inputs=json.loads((HERE/'power_chain.json').read_text())['rows']
    outputs=[]
    for m,seed,example_i in [(2,'fifteen',6),(3,'fifteen_extended',9)]:
        c=next(r['first_certificate'] for r in inputs if r['seed']==seed and r['half_gap_count']==m)
        W,V=c['source_word'],c['final_word'];L=len(W);r=2*m
        a,b,d=affine(W);aa,bb,dd=affine(V)
        require(d==dd and aa==3**r*a and b-a==bb-aa,'complete word identity')
        weak,mod=guard(W)
        require((weak,mod)==guard(V,3**r),'both weak native guards')
        strong,smod=guard(W+'O')
        require((strong,smod)==guard(V+'O',3**r),'odd-endpoint guard')
        require(strong%8==3,'actual odd power-unit slice')
        ell,period=exponent_lift(strong,L+1)
        i=example_i
        target=-1+2*3**(i-1)
        k=ell+period*((target-ell)*pow(period,-1,3**i)%(3**i))
        require(k%2==1 and (k+1)%3**(i-1)==0 and (k+1)%3**i!=0,
                'full original ternary reserve')
        require(pow(2,k+1,3**i)==1 and pow(2,k+1,3**(i+1))!=1,
                'compressed canonical-unit replay')
        require(pow(3,k,smod)==strong and k>=5*L+32 and k>=i+r+1,
                'actual original guard and price threshold')
        require(2**(i+r+1)>3**i and 3**i>2**(i+3),
                'final donor pays but first intermediate does not')
        if m==3:require(3**i>2**(i+5),'second intermediate also exceeds original')
        # Every fixed finite certificate can be replayed without huge exponent materialization.
        U=strong+smod*((-strong)*pow(smod,-1,3**r)%(3**r))
        if U<=3**r:U+=smod*3**r
        upper=replay(U-1,W);lower=replay(U//3**r-1,V)
        require(upper[-1]==lower[-1] and upper[-1]%2==1,'complete positive replay')
        # For source P_k, every noninitial increment carry is strictly positive
        # and <3^t after a first E; hence the uniform elementary-price estimate.
        require(W[0]=='E','initial even source')
        for t in range(1,L+1):
            ap,bp,dp=affine(W[:t]);delta=bp-ap+dp
            require(0<delta<3**t,'all source increment carries')
        max_i=max(j for j in range(2,40) if 2**(j+r+1)>3**j)
        outputs.append({'gap':r,'length':L,'source_word':W,'final_word':V,
            'source_odds':W.count('O'),'shifted_carry':b-a,
            'weak_U_guard':weak,'weak_modulus':mod,'strong_U_guard':strong,
            'strong_modulus':smod,'power_exponent_class':ell,'power_exponent_period':period,
            'largest_reserve_with_final_price':max_i,'example_reserve':i,
            'example_k':k,'example_k_period':period*3**i,
            'elementary_price_threshold_k':5*L+32,
            'waypoint_edge_clocks':c['edge_clocks']})
    (HERE/'chain_certificates.json').write_text(json.dumps({'certificates':outputs,
        'scope':'Two exact guarded fragments; unbounded gap connectivity and fixed-integer occurrence are open.'},indent=2)+'\n')
    print(json.dumps(outputs,indent=2))


if __name__=='__main__':main()
