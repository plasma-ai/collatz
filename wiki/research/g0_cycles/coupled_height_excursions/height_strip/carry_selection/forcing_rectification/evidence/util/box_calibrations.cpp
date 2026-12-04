#include <algorithm>
#include <cstdint>
#include <functional>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using V=std::vector<int>;using W=std::vector<int64_t>;
int64_t powi(int b,int e){int64_t x=1;while(e--)x*=b;return x;}
int64_t rho(const V&w){int64_t n=0;int E=0;for(int e:w){n=3*n+(int64_t(1)<<E);E+=e;}return n;}
void compositions(int n,int a,const std::function<void(const V&)>&f){V w(n);std::function<void(int,int)>go=[&](int i,int left){if(i==n-1){w[i]=left;f(w);return;}for(int e=1;e<=left-(n-i-1);++e){w[i]=e;go(i+1,left-e);}};go(0,a);}
template<typename T>void arr(const T&a){std::cout<<'[';bool first=true;for(auto z:a){if(!first)std::cout<<',';first=false;std::cout<<z;}std::cout<<']';}
int main(int argc,char**argv){
 int t=argc>1?std::atoi(argv[1]):7,a=argc>2?std::atoi(argv[2]):12;
 if(!((t==7&&a==12)||(t==9&&a==15)||(t==7&&a==13))){std::cerr<<"outside checked 64-bit domain\n";return 2;}
 int64_t D=(int64_t(1)<<a)-powi(3,t),M=(int64_t(1)<<a)+powi(3,t),C=D*M;
 struct Target{V v;W ns;int64_t needed;};std::vector<Target> ts;
 compositions(t,a,[&](const V&v){W ns(t);ns[0]=rho(v);for(int i=0;i<t-1;++i)ns[i+1]=(3*ns[i]+D)>>v[i];ts.push_back({v,ns,D/std::gcd(D,ns[0])});});
 std::map<int64_t,std::vector<const Target*>> candidates;
 for(int64_t g=1;g<=D;++g)if(D%g==0)for(const Target&z:ts)if(g%z.needed==0)candidates[g].push_back(&z);
 uint64_t total=0,domain=0,occupied=0,boxempty=0;std::map<int64_t,std::pair<uint64_t,uint64_t>> counts;
 compositions(2*t,2*a,[&](const V&w){
 ++total;bool primitive=true;for(int p=1;p<2*t;++p)if((2*t)%p==0){bool same=true;for(int i=p;i<2*t;++i)if(w[i]!=w[i%p]){same=false;break;}if(same){primitive=false;break;}}if(!primitive)return;
 V h(2*t),ell(2*t),r(2*t),H(t),al(t);int sum=0;for(int j=0;j<t;++j)sum+=w[j];
 for(int i=0;i<2*t;++i){h[i]=sum-a;ell[i]=std::max(-h[i],0);r[i]=std::max(h[i],0);sum+=w[(i+t)%(2*t)]-w[i];}
 for(int i=0;i<t;++i){H[i]=std::abs(h[i]);al[i]=w[i]+ell[i]-ell[i+1];}
 if(*std::min_element(H.begin(),H.end())==*std::max_element(H.begin(),H.end()))return;++domain;
 W ns(2*t);ns[0]=rho(w);int64_t d0=C/std::gcd(C,ns[0]),g0=std::gcd(d0,D);
 for(const auto&item:candidates){int64_t g=item.first;const auto&cand=item.second;if(g%g0)continue;int64_t d=std::lcm(d0,g);
 if(cand.empty())continue;++occupied;++counts[g].first;if(g==D)continue; // q=0 is integral and lies strictly below S
 for(int i=0;i<2*t-1;++i)ns[i+1]=(3*ns[i]+C)>>w[i];W F(t);
 for(int i=0;i<t;++i){int64_t z=(ns[i]<<ell[i])+(ns[i+t]<<r[i]);if(z%M){std::cerr<<"F not integral\n";std::exit(3);}F[i]=z/M;}
 int boxed=0;
 for(const auto*z:cand){V q(t);for(int i=1;i<t;++i)q[i]=q[i-1]+z->v[i-1]-al[i-1];int mi=*std::min_element(q.begin(),q.end());for(int&x:q)x-=mi;
  bool fits=true;for(int i=0;i<t;++i)if((z->ns[i]<<q[i])>=F[i]){fits=false;break;}if(fits){++boxed;break;}
 }
 if(!boxed){++boxempty;++counts[g].second;if(boxempty<=3){std::cout<<"BOX_EMPTY d="<<d<<" g="<<g<<" w=";arr(w);std::cout<<" alpha=";arr(al);std::cout<<" F=";arr(F);std::cout<<" candidates="<<cand.size()<<'\n';}}
 }
 });
 std::cout<<"t="<<t<<" a="<<a<<" total="<<total<<" domain="<<domain<<" occupied_word_modulus_pairs="<<occupied<<" boxempty="<<boxempty<<'\n';
 for(const auto&[g,nn]:counts)std::cout<<"g="<<g<<" occupied="<<nn.first<<" boxempty="<<nn.second<<'\n';
 return boxempty?1:0;
}
