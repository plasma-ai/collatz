"""Native failures, parameterized families, aperiodic certificates and controls."""

from fractions import Fraction as F

from source_clock_checks import need, v2
from mixed_lattice import cone_certificate, native_replay
from mixed_reconstruction import certificate
from mixed_bank import bank, native_prefix_with_exit


def coefficients(word):
    h,C=0,0
    for tag in word:
        if tag=="f":
            C=9*C+5*8**h
            h+=1
        else:
            C=81*C+73*8**h
            h+=2
    return h,C


def source(word):
    h,C=coefficients(word)
    M=2*8**h
    return ((8**h-C)*pow(9**h,-1,M))%M


def cone_minimum_checks():
    count=0
    for e in range(2,11):
        M=1<<e
        for R in range(0,M,2):
            for low,high in ((0,1),(-1,5)):
                a,d=cone_certificate(R,M,low,high)
                brute=next(q for q in range(1,M+2,2)
                           if -(-((R-high)*q)//M) <= ((R-low)*q)//M)
                need(d==brute,"minimum odd denominator, independent brute force")
                need(low*d<=a<=high*d and (R*d-a)%M==0,"cone validity")
                count+=1
    return count


def cone_failure_and_repair():
    word="gfffffgfffggfg"
    p=source(word)
    Y=p+5
    rows=[]
    upper=F(0)
    for j in range(1,len(word)+1):
        h,C=coefficients(word[:j])
        M=2*8**h
        a,d=cone_certificate(Y,M,-1,5)
        U=F(M,d)+5
        upper=max(upper,U)
        need((d*Y-a)%M==0,"one original in every prefix cone")
        rows.append({"motifs":j,"weight":h,"a":a,"d":d,"all_cone_upper":str(U)})
    h,C=coefficients(word)
    M=2*8**h
    need(upper<1<<h,"all independent bounded-cone prefix bounds fail")
    a,d=315372,31609
    need(0<a<M and a%d!=0 and (d*Y-a)%M==0,"positive nonintegral shadow")
    need(F(M+a,d)>1<<h,"signed-shadow payment")
    q=F(a,d)-5
    need(q>0,"positive rational source")
    qn=q
    for tag in word:
        for exponent in ((1,2) if tag=="f" else (1,1,2,2)):
            z=3*qn+1
            need(v2(z.numerator)-v2(z.denominator)==exponent,"native positive rational shadow")
            qn=z/(1<<exponent)
    native_replay(p,word)
    # A positive integer reconstruction may have dividend zero.
    need(source("gf")==71,"integer-shadow fixture")
    need(1*(71+5)-76==0,"the forbidden zero dividend is actual")
    return {"word":word,"h":h,"p":p,"threshold":1<<h,
            "all_prefix_cone_upper":str(upper),"prefixes":rows,
            "repair":{"a":a,"d":d,"raw_lower":str(F(M+a,d)),
                      "positive_rational_source":str(q),"rational_terminal":str(qn)},
            "integer_zero_dividend":{"word":"gf","p":71,"h":3,"a":76,"d":1}}


def parameterized_families():
    records=[]
    for k in (0,1,2,3,4,8,16,32,64,128):
        word="f"*k+"g"
        p=source(word)
        h=k+2
        M=2*8**h
        r=(3*pow(9,-k-2,32))%32
        need(p+5==4*8**k*r,"f^k g exact source formula")
        need(32*(p+5)%M==0,"even-denominator dividend")
        need(M//32==4*8**k and M//32>=1<<h,"f^k g all-k source clock")
        native_replay(p,word)
        records.append({"word":"f^k g","k":k,"source_bits":p.bit_length(),
                        "r_mod_32":r,"a":0,"d":32})
    for k in (1,2,3,4,8,16,32,64,128):
        word="g"*k+"f"
        p=source(word)
        h=2*k+1
        M=2*8**h
        need((136*(p+5)-96)%M==0,"transported repeated-g certificate")
        need(F(M+96,136)>=1<<h,"g^k f all-k source clock")
        native_replay(p,word)
        records.append({"word":"g^k f","k":k,"source_bits":p.bit_length(),"a":96,"d":136})
    return records


def thue_morse_tests():
    rows=[]
    for length in (1,2,4,8,16,32,64,128,256,512):
        word="".join("g" if j.bit_count()%2 else "f" for j in range(length))
        p=source(word)
        Y=p+5
        h,C=coefficients(word)
        M=2*8**h
        lower,witness,integers,count=certificate(Y,M,h,True)
        need(lower>=1<<h,"aperiodic family bounded-height certificate")
        # One final comparison vector, transported through all prefixes.
        # Q is its coefficient-cleared lattice coordinate, not new income.
        a,d=witness["a"],witness["d"]
        need(a%2==0,"initial even lattice numerator")
        Q=a//2
        for tag in word:
            if tag=="f":
                need(Q%8==0,"f nested-lattice kernel")
                Q=9*Q//8
            else:
                need((81*Q-6*d)%64==0,"g nested-lattice kernel")
                Q=(81*Q-6*d)//64
        P=(5*(9**h-8**h)-C)//12
        need(9**h*a-12*P*d==M*Q,"one-vector complete lattice transport")
        native_replay(p,word)
        row={"motif_count":length,"h":h,"source_bits":p.bit_length(),
             "witness_a":witness["a"],"witness_d":witness["d"],
             "integer_vectors":integers,"small_vectors":count}
        if length<=128 or length==512:
            path,complete_h=native_prefix_with_exit(p)
            need(complete_h>=h and Y>=1<<complete_h,"actual completed word through exit")
            replay=bank(p,path,exit_last=True)
            row["one_original_bank"]={"completed_weight":complete_h,"T":replay["T"],
                                       "K":replay["K"],"min_slack":replay["min_slack"]}
        rows.append(row)
    return rows


def general_lattice_checks():
    checked=0
    misses=[]
    for h in range(1,6):
        M=2*8**h
        for R in range(0,M,2):
            Y=R if R>5 else R+M
            lower,witness,_,_=certificate(Y,M,h,True)
            need((lower>=1<<h) <= (Y>=1<<h),"no false bounded-height certificate")
            if Y>=1<<h and lower<1<<h:
                misses.append({"h":h,"Y":Y})
            checked+=1
    return {"even_residue_classes":checked,"weights":"1..5",
            "finite_Euclidean_candidate_misses":misses,
            "scope":"algorithm check; the equivalence is proved in the attack text"}


def controls():
    out=[]
    for multiplier,offset,p,wanted in ((3,-1,5,4),(3,-1,17,2224),(5,1,13,-36),(5,1,17,-48)):
        n=p; A=C=0
        for t in range(1,101):
            z=multiplier*n+offset
            a=v2(z)
            n=z>>a
            C=multiplier*C+offset*(1<<A)
            A+=a
            if n==p:
                break
        else:
            raise RuntimeError("native control lap censor")
        D=(1<<A)-C-multiplier**t
        need(D==wanted,"native cycle D")
        need((1<<A)*p==multiplier**t*p+C,"cycle affine equation")
        out.append({"multiplier":multiplier,"offset":offset,"p":p,"lap_time":t,"D":D})
    return out
