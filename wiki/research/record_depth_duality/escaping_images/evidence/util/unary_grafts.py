"""Check fixed native graft witnesses, independently of their phase search."""
from collections import Counter
from .common import require, native, predecessors


def check(row):
    n,d,q=row['n'],row['d'],row['q']
    require(isinstance(n,int) and 1<=n<=d and isinstance(q,int) and q>=2)
    Y=1<<q
    target=row['target_root']
    word=row['word']
    require(len(word)==d and set(word)<={'E','O'} and word[-1]=='O')
    require(8*Y<9*target and target<Y and target%4==3)
    path=[target]
    for letter in word:
        v=path[-1]
        if letter=='E':
            u=2*v
        else:
            require((2*v-1)%3==0)
            u=(2*v-1)//3
        require(0<u<Y and native(u)==v)
        path.append(u)
    require(len(set(path))==d+1)
    for i,v in enumerate(path):
        require(predecessors(v,Y)==path[i+1:i+2])
        if i<d and 2*v>=Y:
            require(predecessors(2*v,2*Y)==[])
    leaf=path[-1]
    require(2*leaf>Y and 3*leaf<2*Y and leaf%3==1)
    require((4*leaf-1)%3==0)
    root=(4*leaf-1)//3
    require((root,leaf)==(row['root'],row['return_vertex']))
    require(root%4==1 and 2*Y<3*root and 9*root<8*Y)
    require(Y<=native(root)<2*Y and native(native(root))==leaf)
    require(predecessors(2*leaf,2*Y)==[root])
    require((root+1)%(3**n)==0)
    source=(1<<n)*((root+1)//(3**n))-1
    require(source==row['source'])
    x=source
    for _ in range(n):
        require(0<x<Y and x%2==1)
        x=native(x)
    require(x==root)
    final_root=native(target)
    require(final_root%2==1 and Y<=final_root<2*Y)
    require(predecessors(final_root,2*Y)==[target])
    require(native(final_root)>=2*Y)
    if q<=18:
        vertices=[final_root]
        seen={final_root}
        for v in vertices:
            for u in predecessors(v,2*Y):
                require(u not in seen)
                seen.add(u)
                vertices.append(u)
        large_height={}
        old_height={}
        for v in reversed(vertices):
            large_height[v]=max((large_height[u]+1 for u in predecessors(v,2*Y)),default=0)
            if v<Y:
                old_height[v]=max((old_height[u]+1 for u in predecessors(v,Y)),default=0)
        require(old_height[target]==d and old_height[root]>=n)
        M=max(old_height.values())
        H=large_height[final_root]+1
        require(H-(M+1)>=n+3)
        old_hist=Counter(old_height.values())
        new_hist=Counter(large_height.values())
        for b in (0,2,4,8):
            deficit=max(sum(count for h,count in new_hist.items() if h>=m+b)
                        -sum(count for h,count in old_hist.items() if h>=m)
                        for m in range(H+1))
            require(deficit>=max(0,n+3-b))
        expected={1:(226,31,52),2:(19,5,12),3:(73,12,26)}
        require((len(vertices),M+1,H)==expected[n])
    print(f'retained complete unary graft: n={n}, d={d}, q={q}')
