#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <limits>
using U=uint64_t;
int main(int argc,char**argv){
 if(argc!=4)return 2;
 U b=strtoull(argv[1],nullptr,10),L=strtoull(argv[2],nullptr,10);int Kmax=atoi(argv[3]);
 if(!(b&1)||!(L&1)||Kmax<1||L>(std::numeric_limits<U>::max()-b)/3)return 2;
 std::vector<uint8_t>state((L+1)/2,0);std::vector<U>path;
 U edges=0,cycles=0;
 for(U start=1;start<=L;start+=2){
  if(state[start/2])continue;U x=start;path.clear();
  while(x<=L && !state[x/2]){state[x/2]=1;path.push_back(x);U z=3*x+b;x=z>>__builtin_ctzll(z);++edges;}
  if(x<=L && state[x/2]==1){
   auto it=std::find(path.begin(),path.end(),x);if(it==path.end())return 3;std::vector<U>xs(it,path.end());int K=xs.size();++cycles;
   if(K>1 && K<=Kmax){
    U M=*std::max_element(xs.begin(),xs.end()),m=*std::min_element(xs.begin(),xs.end());
    std::vector<int>e(K),h(K),order(K),rank(K);std::vector<U>z(K);int A=0,q=0;
    for(int i=0;i<K;i++){e[i]=__builtin_ctzll(3*xs[i]+b);A+=e[i];h[i]=63-__builtin_clzll(M/xs[i]);z[i]=xs[i]<<h[i];order[i]=i;q+=2*xs[i]<M;}
    std::sort(order.begin(),order.end(),[&](int i,int j){return z[i]<z[j];});for(int i=0;i<K;i++)rank[order[i]]=i;
    bool mech=true;for(int i=0;i<K;i++)if(rank[(i+1)%K]!=(rank[i]+A-K)%K)mech=false;
    U gap=2*z[order[0]]-M;for(int i=1;i<K;i++)gap=std::min(gap,z[order[i]]-z[order[i-1]]);
    std::cout<<"{\"b\":"<<b<<",\"K\":"<<K<<",\"A\":"<<A<<",\"M\":"<<M<<",\"m\":"<<m<<",\"q\":"<<q<<",\"gap\":"<<gap<<",\"mech\":"<<(mech?"true":"false")<<",\"word\":[";
    for(int i=0;i<K;i++)std::cout<<(i?",":"")<<e[i];std::cout<<"],\"xs\":[";for(int i=0;i<K;i++)std::cout<<(i?",":"")<<xs[i];std::cout<<"]}\n";
   }
  }
  for(U y:path)state[y/2]=2;
 }
 if(edges!=(L+1)/2)return 4;
 std::cerr<<"b="<<b<<" bound="<<L<<" edges="<<edges<<" cycles="<<cycles<<"\n";
}
