// Exhaustive two/three disjoint adjacent-bit swaps on coprime positive cells K<=10.
// Every source is made ordinary for its exact native offset D/gcd(D,C).
#include <algorithm>
#include <array>
#include <stdexcept>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
void require(bool value){if(!value)throw std::runtime_error("exact check failed");}
using I=long long; using U=unsigned long long;
int K,A;std::array<int,24> e{},z{}; U cells=0,sources=0,proper=0,tests2=0,tests3=0,lower2=0,lower3=0,repair=0;
U nonrot2=0,nonrot3=0,fullzero2=0,fullzero3=0;
I pow3(int k){I r=1;while(k--)r*=3;return r;}
I carry(const std::vector<int>&w){I c=0,p=1;for(int b:w){c=(b?3:1)*c+b*p;p*=2;}return c;}
I maxodd(const std::vector<int>&w,I d){I x=carry(w),best=0;for(int b:w){if(b)best=std::max(best,x);x=(b?3*x+d:x)/2;}require(x==carry(w));return best;}
U mask(const std::vector<int>&w){U r=0;for(int i=0;i<A;++i)r|=(U)w[i]<<i;return r;}
U rot(U x,int j){U bound=(1ULL<<A)-1;return ((x>>j)|(x<<(A-j)))&bound;}
bool canon(){for(int j=1;j<K;++j){for(int i=0;i<K;++i){if(e[(i+j)%K]<e[i])return false;if(e[(i+j)%K]>e[i])break;}}return true;}
void printv(const std::vector<int>&v){std::cout<<"[";for(size_t i=0;i<v.size();++i){if(i)std::cout<<",";std::cout<<v[i];}std::cout<<"]";}
void test(){
 if(!canon())return;++sources;
 std::vector<int>w;for(int j=0;j<K;++j){w.push_back(1);for(int i=1;i<e[j];++i)w.push_back(0);}
 I d=(1LL<<A)-pow3(K),c=carry(w),g=std::gcd(d,c),mx=maxodd(w,d);
 if(g>1)++proper;
 U original=mask(w);std::set<U> rotations;for(int i=0;i<A;++i)rotations.insert(rot(original,i));
 std::vector<int>atoms;for(int i=0;i<A;++i)if(w[i]!=w[(i+1)%A])atoms.push_back(i);
 bool has2=false,has3=false;std::vector<int>witness,witnesscuts;I witnessdelta=0;
 for(int r=2;r<=3;++r){
  for(size_t i=0;i<atoms.size();++i)for(size_t j=i+1;j<atoms.size();++j){
   int ki=(r==2?atoms.size():j+1),ke=(r==2?atoms.size()+1:atoms.size());
   for(int kk=ki;kk<ke;++kk){
    std::vector<int>ss{atoms[i],atoms[j]};if(r==3)ss.push_back(atoms[kk]);
    U occupied=0;bool disjoint=true;for(int p:ss){U m=(1ULL<<p)|(1ULL<<((p+1)%A));if(m&occupied)disjoint=false;occupied|=m;}if(!disjoint)continue;
    (r==2?tests2:tests3)++;
    auto v=w;for(int p:ss)std::swap(v[p],v[(p+1)%A]);
    // Take a cut not inside any of the swapped pairs, so disjoint defects add.
    int origin=std::find(ss.begin(),ss.end(),A-1)!=ss.end()?1:0;
    auto wr=w,vr=v;std::rotate(wr.begin(),wr.begin()+origin,wr.end());std::rotate(vr.begin(),vr.begin()+origin,vr.end());
    I delta=0,cr=carry(wr);for(int p:ss){auto u=wr;int q=(p+A-origin)%A;require(q<A-1);std::swap(u[q],u[q+1]);delta+=carry(u)-cr;}
    require(carry(vr)-cr==delta);
    if(rotations.count(mask(v)))continue;
    (r==2?nonrot2:nonrot3)++;
    if(delta%d==0){
     (r==2?fullzero2:fullzero3)++;
     std::cout<<"{\"kind\":\"full_D_zero\",\"word\":";printv(std::vector<int>(e.begin(),e.begin()+K));std::cout<<",\"target_bits\":";printv(v);std::cout<<",\"cuts\":";printv(ss);std::cout<<",\"D\":"<<d<<",\"native_b\":"<<d/g<<",\"modulus\":"<<g<<",\"origin\":"<<origin<<",\"source_max_numerator\":"<<mx<<",\"target_max_numerator\":"<<maxodd(v,d)<<",\"delta_at_safe_cut\":"<<delta<<"}"<<std::endl;
    }
    if(carry(v)%g||maxodd(v,d)>=mx)continue;
    (r==2?lower2:lower3)++;
    if(r==2)has2=true;
    else{has3=true;if(witness.empty()){witness=v;witnesscuts=ss;witnessdelta=delta;}}
   }
  }
 }
 if(g>1&&!has2&&has3){++repair;if(repair<=8){std::cout<<"{\"kind\":\"three_swap_repair\",\"word\":";printv(std::vector<int>(e.begin(),e.begin()+K));std::cout<<",\"target_bits\":";printv(witness);std::cout<<",\"cuts\":";printv(witnesscuts);std::cout<<",\"D\":"<<d<<",\"native_b\":"<<d/g<<",\"modulus\":"<<g<<",\"source_max_numerator\":"<<mx<<",\"target_max_numerator\":"<<maxodd(witness,d)<<",\"delta_at_safe_cut\":"<<witnessdelta<<"}"<<std::endl;}}
}
void rec(int i,int rem){if(i==K-1){e[i]=rem;test();return;}for(int x=1;x<=rem-(K-i-1);++x){e[i]=x;rec(i+1,rem-x);}}
int main(){for(K=2;K<=10;++K)for(A=K;A<2*K;++A)if(std::gcd(A,K)==1&&(1LL<<A)>pow3(K)){++cells;rec(0,A);}
std::cout<<"{\"kind\":\"summary\",\"cells\":"<<cells<<",\"sources\":"<<sources<<",\"proper_native_modulus\":"<<proper<<",\"two_tests\":"<<tests2<<",\"three_tests\":"<<tests3<<",\"two_nonrotation\":"<<nonrot2<<",\"three_nonrotation\":"<<nonrot3<<",\"two_delta_zero_fullD\":"<<fullzero2<<",\"three_delta_zero_fullD\":"<<fullzero3<<",\"two_lower\":"<<lower2<<",\"three_lower\":"<<lower3<<",\"three_repairs\":"<<repair<<"}"<<std::endl;
}
