"""Exact same-price word codebooks; discovery, with declared finite scope."""
import argparse,json,math,sys,time
from pathlib import Path
from common import OLD_EVIDENCE
sys.path.insert(0,str(OLD_EVIDENCE))
from util.fixed_input import target_parameter
P=243*(1<<3940)
OUT=Path(__file__).resolve().parent.parent/'output'
OUT.mkdir(parents=True,exist_ok=True)

def need(x,m):
    if not x:raise RuntimeError(m)

def data(w):
    C=1;o=0
    for c in w:
        C*=2
        if c=='O':C+=3**o;o+=1
    return len(w),o,C

def code(L,O):
    need(O>=8 and O<=L,'scope')
    period=3**(O-7); modulus=3**O
    mul=pow(2,P%(2*3**(O-1)),modulus)
    z=(3*pow(2,526+L,modulus))%modulus
    residues={}
    for t in range(period):
        need(z not in residues,'exact induced period')
        residues[z]=t;z=z*mul%modulus
    need(z==(3*pow(2,526+L,modulus))%modulus,'period closes')
    counts=[0]*period;words={};vis=0;p3=[3**j for j in range(O+1)]
    start=time.monotonic()
    def visit(e,o,C,w):
        nonlocal vis
        if e==L-O:
            while o<O:C=2*C+p3[o];o+=1;w+='O'
            vis+=1
            t=residues.get(C%modulus)
            if t is not None:counts[t]+=1;words.setdefault(t,w)
            return
        if o==O:
            C<<=L-O-e;w+='E'*(L-O-e);vis+=1
            t=residues.get(C%modulus)
            if t is not None:counts[t]+=1;words.setdefault(t,w)
            return
        visit(e+1,o,2*C,w+'E')
        visit(e,o+1,2*C+p3[o],w+'O')
    visit(0,0,1,'')
    need(vis==math.comb(L,O),'complete word count')
    D=1024*3**O-2187*2**L
    need(D>0 and 2**526>1129*3**O,'uniform full-price positivity')
    hard=target_parameter()%period
    r={'L':L,'O':O,'E':L-O,'ternary_depth':O-7,'period':period,
       'words':vis,'covered_classes':len(words),'native_words':sum(counts),
       'hard_residue':hard,'hard_word':words.get(hard),
       'known_word_guard':None,'seconds':time.monotonic()-start,
       'scope':'all rearrangements of these L/O counts, all positive family parameters'}
    known='EEOOEEOOOOOEOEOEOOEOOOOO'
    if (L,O)==(24,16):
        ll,oo,C=data(known);need((ll,oo)==(24,16),'calibration counts')
        need(residues[C%modulus]==16469,'exact L13053 guard')
        r['known_word_guard']=16469
        r['siblings']=[{'t':3347+d*6561,'count':counts[3347+d*6561],
                         'word':words.get(3347+d*6561)} for d in range(3)]
    # Every covered class retains a literal inverse word and its full constant.
    saved={'summary':r,'certificates':[{'residue':t,'word':w,'C':data(w)[2],
           'count':counts[t]} for t,w in sorted(words.items())]}
    (OUT/f'code_{L}_{O}.json').write_text(json.dumps(saved,indent=2)+'\n')
    print(json.dumps(r),flush=True)
    return r
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('L',type=int);ap.add_argument('O',type=int)
    a=ap.parse_args();code(a.L,a.O)
