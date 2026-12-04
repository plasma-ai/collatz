#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <queue>
#include <stdexcept>
#include <string>
#include <vector>
using U=uint64_t;using I=int64_t;using W=unsigned __int128;
void need(bool b,const char*s){if(!b)throw std::runtime_error(s);}
struct Edge{int to,rev;U cap;};
struct Dinic{
 std::vector<std::vector<Edge>> g;std::vector<int> level,it;
 explicit Dinic(int n):g(n),level(n),it(n){}
 void add(int u,int v,U cap){Edge a{v,(int)g[v].size(),cap},b{u,(int)g[u].size(),0};g[u].push_back(a);g[v].push_back(b);}
 bool bfs(int s,int t){std::fill(level.begin(),level.end(),-1);std::queue<int>q;q.push(s);level[s]=0;while(!q.empty()){int u=q.front();q.pop();for(auto&e:g[u])if(e.cap&&level[e.to]<0){level[e.to]=level[u]+1;q.push(e.to);}}return level[t]>=0;}
 U dfs(int u,int t,U f){if(u==t)return f;for(int&i=it[u];i<(int)g[u].size();i++){Edge&e=g[u][i];if(e.cap&&level[e.to]==level[u]+1){U z=dfs(e.to,t,std::min(f,e.cap));if(z){e.cap-=z;g[e.to][e.rev].cap+=z;return z;}}}return 0;}
 U maxflow(int s,int t,U bound){U total=0;while(bfs(s,t)){std::fill(it.begin(),it.end(),0);while(U z=dfs(s,t,bound-total)){total+=z;need(total<=bound,"flow bound");} }return total;}
};
struct Pair{int u,v;bool adjacent;};
int main(int argc,char**argv){
 need(argc==3||argc==4,"input output optional-mode-mask");int modes=argc==4?std::stoi(argv[3]):7;std::ifstream f(argv[1]);std::ofstream out(argv[2]);need(bool(f)&&bool(out),"files");
 int n,depths,e;f>>n>>depths>>e;need(n>0&&n<=100000&&depths<64&&e>=0,"input bounds");
 std::vector<U>x(n);for(auto&xx:x)f>>xx;
 std::vector<Pair>pairs(e);for(auto&v:pairs)f>>v.u>>v.v>>v.adjacent;
 std::vector<I>d(n);std::vector<U>type(n);out<<"[\n";bool first=true;
 // Exercise the 64-bit capacity path before using it for a certificate.
 {Dinic g(3);g.add(0,1,U(1)<<40);g.add(1,2,U(1)<<40);need(g.maxflow(0,2,U(1)<<40)==(U(1)<<40),"64-bit flow regression");}
 for(int r=1;r<=depths;r++){
  for(auto&v:d)f>>v;for(auto&v:type)f>>v;need(bool(f),"complete input");
  U totalp=0,totaln=0;for(auto v:d){if(v>0)totalp+=v;else totaln+=-v;}need(totalp<(U(1)<<62)&&totaln<(U(1)<<62),"total range");
  for(int mode=0;mode<3;mode++){
   if(!(modes&(1<<mode)))continue;
   std::vector<std::pair<int,int>> arcs;std::vector<int>deg(n);
   for(auto e:pairs){if(mode==1&&!e.adjacent)continue;if(mode==2&&type[e.u]!=type[e.v])continue;
    int u=e.u,v=e.v;if(d[u]<0&&d[v]>0)std::swap(u,v);if(d[u]>0&&d[v]<0){arcs.push_back({u,v});deg[u]++;}}
   U isolated=0;for(int u=0;u<n;u++)if(d[u]>0&&!deg[u])isolated+=d[u];
   Dinic graph(n+2);for(int u=0;u<n;u++){if(d[u]>0)graph.add(n,u,d[u]);else if(d[u]<0)graph.add(u,n+1,-d[u]);}
   for(auto [u,v]:arcs)graph.add(u,v,totalp+1);
   U flow=graph.maxflow(n,n+1,totalp),remaining=totalp-flow;
   std::vector<int>cutp,cutn;U cp=0,cn=0;for(int u=0;u<n;u++)if(graph.level[u]>=0){if(d[u]>0){cutp.push_back(u);cp+=d[u];}else if(d[u]<0){cutn.push_back(u);cn+=-d[u];}}
   for(auto [u,v]:arcs)need(!(graph.level[u]>=0&&graph.level[v]<0),"no crossing infinite arc");
   need(cp>=cn&&cp-cn==remaining,"cut equals residual demand");
   std::vector<U>p(n),s(n);for(int u=0;u<n;u++){p[u]=d[u]>0?d[u]:0;s[u]=d[u]<0?-d[u]:0;}
   std::vector<U>rounds;for(int j=0;j<4;j++){
    std::vector<U>den(n),income(n),offers(arcs.size());for(auto [u,v]:arcs)den[v]+=p[u];
    for(size_t i=0;i<arcs.size();i++){auto [u,v]=arcs[i];offers[i]=den[v]?U(W(s[v])*p[u]/den[v]):0;income[u]+=offers[i];}
    std::vector<U>spent(n),paid(n);for(size_t i=0;i<arcs.size();i++){auto [u,v]=arcs[i];U z=income[u]>p[u]?U(W(offers[i])*p[u]/income[u]):offers[i];spent[v]+=z;paid[u]+=z;}
    U totalleft=0;for(int u=0;u<n;u++){need(spent[u]<=s[u]&&paid[u]<=p[u],"simultaneous supplier and recipient capacities");s[u]-=spent[u];p[u]-=paid[u];totalleft+=p[u];}rounds.push_back(totalleft);need(totalleft>=remaining,"flow optimum lower bound");
   }
   if(!first)out<<",\n";first=false;
   out<<"{\"r\":"<<r<<",\"mode\":"<<mode<<",\"demand\":"<<totalp<<",\"supply\":"<<totaln<<",\"optimal_residual\":"<<remaining<<",\"isolated\":"<<isolated<<",\"cut_positive_count\":"<<cutp.size()<<",\"cut_negative_count\":"<<cutn.size()<<",\"cut_positive_capacity\":"<<cp<<",\"cut_negative_capacity\":"<<cn<<",\"split\":[";
   for(int j=0;j<4;j++){if(j)out<<',';out<<rounds[j];}out<<"],\"positive_cut\":[";
   for(size_t j=0;j<cutp.size();j++){if(j)out<<',';out<<x[cutp[j]];}out<<"],\"negative_cut\":[";
   for(size_t j=0;j<cutn.size();j++){if(j)out<<',';out<<x[cutn[j]];}out<<"]}";
  }
  std::cout<<"depth "<<r<<"/"<<depths<<std::endl;
 }
 out<<"\n]\n";
}
