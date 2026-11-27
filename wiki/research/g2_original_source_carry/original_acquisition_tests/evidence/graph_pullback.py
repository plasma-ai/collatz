"""Use known W8 graph inverse words before the finite ternary unlock/burst."""
from fractions import Fraction as F
from inverse_bursts import ev,N,P,construct,initial
def run():
    rows=[]
    for p,k in [(13,4),(15,4),(631,10),(835,10)]:
        best=None
        for policy in range(-1,16):
            row=construct(p,k,policy,len(ev.P))
            aa,bb=initial(p,k,len(ev.P))
            s0=F(p,2**k);state=(s0,4*s0-4);graphword=''
            x,_=ev.word_run(N,len(ev.P));y=bb
            # Every source starts at the same original cut. This finite word
            # is the actual given graph tail, not a fresh inverse acquisition.
            for j in range(2):
                k0=(state[0].denominator&-state[0].denominator).bit_length()-1
                q=state[1]-4*state[0]-1
                qh,head=ev.rational_run(q,24-k0)
                value=qh-5*state[0]*2**k0*F(3)**(head.count('1')-16)
                _,tail=ev.rational_run(value,k0+1)
                w=head+tail
                state=ev.affine_tile(state,ev.w(8),w)
                x,iw=ev.word_run(x,25);y,ow=ev.word_run(y,25)
                ev.require(iw==ev.w(8) and ow==w,'known graph inverse suffix')
                graphword+=w
            original_state=(F(p,2**k),F(-5))
            a,b=state
            q=b-4*a-1
            ev.require(q in (F(-5),F(-13),F(-14)),'retained valid graph endpoint')
            full=row['source_word']+graphword
            for witness in row['proofs']:
                n,m=int(witness['n']),int(witness['m'])
                xx,iw=ev.word_run(n,len(ev.Q))
                target=a*(xx+1)+b-1
                yy,ow=ev.word_run(m,len(full))
                ev.require(target.denominator==1 and (yy,ow)==(target,full),'original-to-Q full source')
            row.update(graph_suffix=graphword,full_word=full,Q_slope=str(a),Q_q=str(q))
            rows.append(row)
            rank=(row['h'],len(row['source_word']),F(row['bound']))
            if best is None or rank<best[0]:best=(rank,row)
        r=best[1]
    return rows
