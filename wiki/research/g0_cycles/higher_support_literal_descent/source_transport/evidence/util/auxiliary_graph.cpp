// Complete directed-cycle detection for the bounded auxiliary return graph.
// Odd h=1 mod 4; t=v2(3h+1); branches h'=3^r*(3h+1)/2^t, 0<=r<=t-2.
#include <stdexcept>
#include <cstdint>
#include <iostream>
#include <vector>
#include <utility>
void require(bool value){if(!value)throw std::runtime_error("exact check failed");}
using I=long long;
struct Frame { int u; std::size_t next; };
int main(int argc,char**argv){
 I bound=argc>1?std::stoll(argv[1]):1000000;
 int n=(bound-1)/4+1;std::vector<std::vector<std::pair<int,int>>> adj(n);
 I edges=0;for(int i=0;i<n;++i){I h=4LL*i+1,x=3*h+1;int t=0;while(x%2==0){x/=2;++t;}
  require(t>=2);for(int r=0;r<=t-2;++r){if(x<=bound&&x%4==1){adj[i].push_back({int((x-1)/4),r});++edges;}x*=3;}
 }
 std::vector<char> color(n);std::vector<int> parent(n,-1),incoming(n,-1),position(n,-1);
 I backedges=0,nontrivial=0;std::vector<Frame> stack;
 for(int root=0;root<n;++root){if(color[root])continue;color[root]=1;position[root]=0;stack.push_back({root,0});
  while(!stack.empty()){
   auto &f=stack.back();int u=f.u;
   if(f.next==adj[u].size()){color[u]=2;position[u]=-1;stack.pop_back();continue;}
   auto [v,r]=adj[u][f.next++];
   if(!color[v]){parent[v]=u;incoming[v]=r;color[v]=1;position[v]=stack.size();stack.push_back({v,0});}
   else if(color[v]==1){++backedges;if(u==0&&v==0)continue;++nontrivial;
    if(nontrivial<=20){int start=position[v];std::cout<<"{\"kind\":\"cycle\",\"h\":[";
     for(int j=start;j<(int)stack.size();++j){if(j>start)std::cout<<",";std::cout<<4LL*stack[j].u+1;}std::cout<<"],\"r\":[";
     for(int j=start+1;j<(int)stack.size();++j){if(j>start+1)std::cout<<",";std::cout<<incoming[stack[j].u];}
     if((int)stack.size()>start+1)std::cout<<",";std::cout<<r<<"]}"<<std::endl;
    }
   }
  }
 }
 std::cout<<"{\"kind\":\"summary\",\"bound\":"<<bound<<",\"vertices\":"<<n<<",\"edges\":"<<edges<<",\"back_edges\":"<<backedges<<",\"nontrivial_back_edges\":"<<nontrivial<<"}"<<std::endl;
}
