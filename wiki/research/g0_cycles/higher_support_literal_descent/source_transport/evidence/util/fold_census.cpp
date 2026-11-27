#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using U = unsigned long long;
int K,A,t,a;
std::array<int,64> e{},s{},v{},valuation{};
U total,primitive,constant_mass,positive,free_denominator;
U carry_changes;
std::vector<std::vector<int>> examples;
std::vector<std::vector<int>> changing_examples;
U power3(int k){ U z=1; while(k--)z*=3; return z; }
bool prim(){for(int p=1;p<K;++p)if(K%p==0){bool ok=true;for(int i=p;i<K;++i)if(e[i]!=e[i%p])ok=false;if(ok)return false;}return true;}
void test(){
  ++total;
  if(!prim())return;
  ++primitive;
  s[0]=0;for(int i=0;i<2*K;++i)s[i+1]=s[i]+e[i%K];
  U Q=0;
  std::array<int,3> oldshape{};
  bool changed=false;
  for(int i=0;i<=t;++i){
    int h1=s[i+t]-s[i]-a, h2=s[i+2*t]-s[i]-2*a;
    int mn=std::min(0,std::min(h1,h2));
    std::array<int,3> shape{-mn,h1-mn,h2-mn};std::sort(shape.begin(),shape.end());
    if(i==0)oldshape=shape;else if(shape!=oldshape)changed=true;
    U q=(1ULL<<(-mn))+(1ULL<<(h1-mn))+(1ULL<<(h2-mn));
    int z=__builtin_ctzll(q); valuation[i]=mn+z;
    q>>=z;
    if(i==0)Q=q; else if(q!=Q)return;
  }
  ++constant_mass;
  for(int i=0;i<t;++i){v[i]=e[i]+valuation[i+1]-valuation[i];if(v[i]<1)return;}
  ++positive;
  if(changed)++carry_changes;
  U d=(1ULL<<a)-power3(t);
  bool coprime=std::gcd(Q,d)==1;
  if(coprime)++free_denominator;
  if(examples.size()<12 || (coprime&&examples.size()<24)){
    std::vector<int> z(e.begin(),e.begin()+K);z.push_back(-1);z.insert(z.end(),v.begin(),v.begin()+t);z.push_back(-1);z.push_back(Q);z.push_back(std::gcd(Q,d));examples.push_back(z);
  }
  if(changed&&changing_examples.size()<6){std::vector<int> z(e.begin(),e.begin()+K);z.push_back(-1);z.insert(z.end(),v.begin(),v.begin()+t);z.push_back(-1);z.push_back(Q);z.push_back(std::gcd(Q,d));changing_examples.push_back(z);}
}
void rec(int i,int remain){if(i==K-1){e[i]=remain;test();return;}for(int j=1;j<=remain-(K-i-1);++j){e[i]=j;rec(i+1,remain-j);}}
int main(){
for(K=3;K<=15;K+=3)for(A=K;A<2*K;++A)if(std::gcd(K,A)==3&&(1ULL<<A)>power3(K)){
 t=K/3;a=A/3;total=primitive=constant_mass=positive=free_denominator=carry_changes=0;examples.clear();changing_examples.clear();rec(0,A);
 std::cout<<"{\"K\":"<<K<<",\"A\":"<<A<<",\"words\":"<<total<<",\"primitive\":"<<primitive<<",\"constant_mass\":"<<constant_mass<<",\"positive\":"<<positive<<",\"free_denominator\":"<<free_denominator<<",\"carry_changes\":"<<carry_changes<<",\"examples\":[";
 for(size_t j=0;j<examples.size();++j){if(j)std::cout<<",";std::cout<<"[";for(size_t q=0;q<examples[j].size();++q){if(q)std::cout<<",";std::cout<<examples[j][q];}std::cout<<"]";}
 std::cout<<"],\"changing_examples\":[";
 for(size_t j=0;j<changing_examples.size();++j){if(j)std::cout<<",";std::cout<<"[";for(size_t q=0;q<changing_examples[j].size();++q){if(q)std::cout<<",";std::cout<<changing_examples[j][q];}std::cout<<"]";}
 std::cout<<"]}"<<std::endl;
}
}
