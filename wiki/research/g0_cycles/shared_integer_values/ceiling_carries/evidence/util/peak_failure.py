from core import *
import json
K,E=3,5;eps,T=balanced(K,E);D=(1<<E)-3**K
ns=numerators([1]*K,eps,T,3,D);B=max(ns)//D
x=7;path=[x];S=0;caps=[]
for j in range(1,K+1):
 v=3*x+1;e=(v&-v).bit_length()-1;S+=e;x=v>>e;path.append(x)
 cap=(E*j+K-1)//K;assert S<=cap;caps.append([S,cap])
assert path[-1]!=path[0] and path[0]<=B
print(json.dumps({'K':K,'E':E,'B':B,'path':path,'prefix_sums_and_caps':caps,'closed':False}))
