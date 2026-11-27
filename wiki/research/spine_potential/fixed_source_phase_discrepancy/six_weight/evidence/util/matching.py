"""Exact height-compatible source matching for ordered suffix capacities.

Greedy uses only integer costs and an explicit augmenting-path matcher.
No optimizer and no all-depth inference from the finite output.
"""
from __future__ import annotations
from collections import defaultdict,deque
from fractions import Fraction as Q
from bisect import bisect_right
from .phase import win
from .capacity import prepare,benefit



def labelled_words(n):
    words=[(1,1,0,1)]
    for k in range(n):
        new=[]
        for r,q,o,m in words:
            de=r%2;do=1-de
            new.append(((r+de*q)//2,q,o,m+de*2**k))
            new.append(((3*(r+do*q)+1)//2,3*q,o+1,m+do*2**k))
        words=new
    if sorted(w[3] for w in words)!=list(range(1,2**n+1)):
        raise AssertionError('least positive source labels')
    return words


def setup(n,carry=True):
    previous,literal,fixed,cells,caps,actual=prepare(n,causal=True)
    labels=labelled_words(n);prevlabels=labelled_words(n-1)
    fixedsources={m for r,q,o,m in labels if o>=n-2}
    common=3**n;L=2**(n-1)
    slots=[]
    for r,q,o,m in prevlabels:
        for lift in (0,1):
            source=m+lift*L
            if source in fixedsources:continue
            slots.append((o,L*r*3**(n-o)+lift*L*common,source))
    slots.sort()
    byheight=defaultdict(list)
    for index,(j,key,m) in enumerate(slots):byheight[j].append((key,index))
    eligible=[]
    for key,r,q,o,cap in cells:
        e=[]
        for j in (o,o-1):
            if j<0:continue
            delta=L*3**(n-j-1) if carry and j==o-1 else 0
            seq=byheight[j]
            cutoff=bisect_right(seq,(key-delta,2**n))
            e.extend(index for t,index in seq[:cutoff])
        eligible.append(e)
    # Every actual first source fits its cell's matching eligibility.
    source_index={m:i for i,(j,key,m) in enumerate(slots)}
    cell_index={(r,q,o):i for i,(key,r,q,o,cap) in enumerate(cells)}
    for r,q,o,m in labels:
        if o<n-2 and source_index[m] not in eligible[cell_index[r,q,o]]:
            raise AssertionError('literal source not eligible')
    return fixed,cells,actual,slots,eligible


def threshold_deficiency(n,cells,slots,costs,level,carry=True):
    """Maximize the adjacent-height Hall cut by an ordered dynamic program."""
    active=defaultdict(lambda:defaultdict(int));source=defaultdict(list)
    for cost,(key,r,q,o,cap) in zip(costs,cells):
        if cost>=level:active[o][key]+=cap
    for j,key,m in slots:source[j].append(key)
    total=sum(sum(group.values()) for group in active.values())
    oldkeys=[-1];oldvalues=[0];oldpaths=[[]]
    # At stage o, pay the slots in height o-1. The final empty stage n+1
    # pays the last slot height n (which is empty here but makes the formula
    # uniform for variants with a larger top family).
    for o in range(n+2):
        states=[-1]+sorted(active[o]);running=0;counts=[0]
        for key in states[1:]:running+=active[o][key];counts.append(running)
        if o==0:
            oldkeys=states;oldvalues=counts;oldpaths=[[key] for key in states]
            continue
        j=o-1;seq=source[j]
        delta=2**(n-1)*3**(n-j-1) if carry and j<n else 0
        pref=[];suff=[None]*len(oldkeys)
        best=None
        for index,value in enumerate(oldvalues):
            if best is None or value>best[0]:best=(value,index)
            pref.append(best)
        best=None
        for index in range(len(oldkeys)-1,-1,-1):
            value=oldvalues[index]-bisect_right(seq,oldkeys[index])
            if best is None or value>best[0]:best=(value,index)
            suff[index]=best
        values=[];paths=[]
        for key,count in zip(states,counts):
            cut=key-delta;boundary=bisect_right(oldkeys,cut)
            choices=[]
            if boundary:
                val,index=pref[boundary-1]
                choices.append((val-bisect_right(seq,cut),index))
            if boundary<len(oldkeys):choices.append(suff[boundary])
            best=max(choices)
            values.append(count+best[0]);paths.append(oldpaths[best[1]]+[key])
        oldkeys=states;oldvalues=values;oldpaths=paths
    deficiency,index=max((v,i) for i,v in enumerate(oldvalues))
    cuts=oldpaths[index]
    # Independently evaluate the claimed cut and its literal neighborhood.
    left=sum(sum(cap for key,cap in active[o].items() if key<=cuts[o])
             for o in range(n+1))
    right=0
    for j in range(n):
        delta=2**(n-1)*3**(n-j-1) if carry else 0
        right+=bisect_right(source[j],max(cuts[j],cuts[j+1]-delta))
    if deficiency!=left-right or deficiency<0:
        raise AssertionError('threshold cut witness')
    return total-deficiency,deficiency,cuts


def matched_greedy(costs,cells,slots,eligible,certificate=False):
    # Each selected copy is a separate left vertex. A cell may be rejected
    # once; its further equal copies cannot become augmentable later.
    owner=[-1]*len(slots);job_cell=[];job_slot=[]
    selected=defaultdict(int);value=0
    for cell in sorted(range(len(cells)),key=lambda i:costs[i],reverse=True):
        if costs[cell]<=0:break
        for _ in range(cells[cell][4]):
            root=len(job_cell);queue=deque([root]);parent={root:None}
            via={};visited=set();free=None;last=None
            while queue and free is None:
                job=queue.popleft();current=cell if job==root else job_cell[job]
                for slot in eligible[current]:
                    if slot in visited:continue
                    visited.add(slot)
                    other=owner[slot]
                    if other==-1:free=slot;last=job;break
                    if other not in parent:
                        parent[other]=job;via[other]=slot;queue.append(other)
            if free is None:break
            job_cell.append(cell);job_slot.append(-1)
            while True:
                owner[free]=last;job_slot[last]=free
                if last==root:break
                free=via[last];last=parent[last]
            selected[cell]+=1;value+=costs[cell]
    for job,(cell,slot) in enumerate(zip(job_cell,job_slot)):
        if owner[slot]!=job or slot not in eligible[cell]:
            raise AssertionError('invalid source matching')
    if len(set(job_slot))!=len(job_slot):raise AssertionError('duplicate source')
    record=dict(value=value,count=len(job_cell),selection=sorted(selected.items()))
    if certificate:
        # For every distinct benefit level, independent unweighted matching
        # and its alternating-reachability vertex cover certify the rank.
        total=0;old=0;certs=[]
        for level in sorted(set(c for c in costs if c>0)):
            active=[i for i,c in enumerate(costs) if c>=level]
            copies=[i for i in active for _ in range(cells[i][4])]
            leftmatch=[-1]*len(copies);rightmatch=[-1]*len(slots)
            for start in range(len(copies)):
                queue=deque([start]);parent={start:None};via={};seen=set()
                end=None;last=None
                while queue and end is None:
                    left=queue.popleft()
                    for right in eligible[copies[left]]:
                        if right in seen:continue
                        seen.add(right);other=rightmatch[right]
                        if other<0:end=right;last=left;break
                        if other not in parent:
                            parent[other]=left;via[other]=right;queue.append(other)
                if end is None:continue
                while True:
                    rightmatch[end]=last;leftmatch[last]=end
                    if last==start:break
                    end=via[last];last=parent[last]
            roots=[i for i,v in enumerate(leftmatch) if v<0]
            leftseen=set(roots);rightseen=set();queue=deque(roots)
            while queue:
                left=queue.popleft()
                for right in eligible[copies[left]]:
                    if right in rightseen:continue
                    rightseen.add(right);other=rightmatch[right]
                    if other<0:raise AssertionError('augmenting path remains')
                    if other not in leftseen:leftseen.add(other);queue.append(other)
            coverleft=set(range(len(copies)))-leftseen
            if any(left not in coverleft and right not in rightseen
                   for left,c in enumerate(copies) for right in eligible[c]):
                raise AssertionError('vertex cover misses edge')
            rank=sum(v>=0 for v in leftmatch)
            if rank!=len(coverleft)+len(rightseen):raise AssertionError('rank duality')
            total+=(level-old)*rank;old=level
            certs.append([level,rank,len(copies)-rank])
        if total!=value:raise AssertionError('weighted matching rank identity')
        record['rank_certificates']=certs
    return record


def run(n,carry=True):
    fixed,cells,actual,slots,eligible=setup(n,carry)
    rows=[]
    for h,j,A,Rint in win(n+1):
        D=2**(n+1);den=A*6**h
        base=sum(benefit(*w,A,D) for w in fixed)
        costs=[benefit(r,q,o,A,D) for key,r,q,o,cap in cells]
        cert=matched_greedy(costs,cells,slots,eligible,certificate=n<=8)
        # Independently integrate the exact threshold-cut dynamic program.
        # This proves the finite optimum from explicit integer cut witnesses;
        # it is not a numerical optimization certificate.
        if n<=10:
            integrated=0;previous_level=0;cutcerts=[]
            for level in sorted(set(c for c in costs if c>0)):
                rank,deficiency,cuts=threshold_deficiency(n,cells,slots,costs,level,carry)
                integrated+=(level-previous_level)*rank;previous_level=level
                cutcerts.append([level,rank,deficiency,cuts])
            if integrated!=cert['value']:raise AssertionError('Hall-cut payment identity')
            cert['threshold_cuts']=cutcerts
        value=base+cert['value']
        actualvalue=base+sum(cost*actual.get((r,q,o),0)
            for cost,(key,r,q,o,cap) in zip(costs,cells))
        if actualvalue>value:raise AssertionError('literal domination')
        row=dict(n=n,h=h,carry=carry,ratio=str(Q(value,den)),passes=2*value<den,
                 literal=str(Q(actualvalue,den)),cells=len(cells),slots=len(slots),
                 edges=sum(map(len,eligible)),certificate=cert)
        sourceprices=[0]*len(slots)
        for cost,edges in zip(costs,eligible):
            for slot in edges:sourceprices[slot]=max(sourceprices[slot],cost)
        row['unpaid_source_dual']=str(Q(base+sum(sourceprices),den))
        rows.append(row)
    return rows
