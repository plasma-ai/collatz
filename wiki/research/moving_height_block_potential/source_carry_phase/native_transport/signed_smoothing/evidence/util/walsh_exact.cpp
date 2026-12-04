// Complete native character check on the explicitly bounded finite domains.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <stdexcept>
#include <tuple>
#include <vector>
using U=unsigned __int128;
using Z=uint64_t;
void need(bool b,const char* text){if(!b)throw std::runtime_error(text);}
int bits(U x){Z hi=x>>64;return hi?128-__builtin_clzll(hi):(x?64-__builtin_clzll(Z(x)):0);}
int valuation(U x){Z lo=x;return lo?__builtin_ctzll(lo):64+__builtin_ctzll(Z(x>>64));}
int main(int argc,char**argv){
 need(argc==2,"one finite height argument required");
 int h=atoi(argv[1]);need(h==12||h==14||h==16,"retained finite height");
 U powers[81];powers[0]=1;for(int j=1;j<=80;j++)powers[j]=3*powers[j-1];
 U eps=U(1)<<44;
 std::map<std::tuple<int,int,int>,std::vector<uint32_t>> labels;
 int total=0,family[2]={0,0},maximumH=0;
 for(Z x=(Z(1)<<h)+1;x<(Z(1)<<(h+1));x+=2){
  U y=x;int t=0,A=0,last=0;
  while(A<=h){U z=3*y+1;int v=valuation(z);last=A;A+=v;t++;y=z>>v;}
  int k=t-(last==h);
  if(!(100*k<99*h&&(eps+1)*powers[k+1]>(U(1)<<(h+45))))continue;
  if((eps+1)*powers[t]<eps*(U(1)<<A))continue;
  int H=bits(powers[t]*x)-1-A;if(H<h)continue;
  need(H<=25,"retained native clock fits exact transform");
  total++;family[t-k]++;maximumH=std::max(maximumH,H);
  U z=(3*y+1)/2;uint32_t pattern=0;
  for(int j=0;j<H;j++){bool bit=z&1;pattern|=uint32_t(bit)<<j;z=bit?(3*z+1)/2:z/2;}
  labels[{t,A,H}].push_back(pattern);
 }
 int expectedN=h==12?311:(h==14?1159:5118);
 int expectedLabels=h==12?21:(h==14?30:40);
 int expectedH=h==12?18:(h==14?22:25);
 need(total==expectedN&&int(labels.size())==expectedLabels&&maximumH==expectedH,
      "complete native source and label domain");
 struct Peak{int64_t square=0,denominator=1;size_t mask=0;};
 Peak peaks[3];
 int trivial=0,transformed=0;
 for(auto& item:labels){
  int H=std::get<2>(item.first);auto& patterns=item.second;int64_t n=patterns.size();
  if(n<=4*h)trivial++; // Also transform small labels to certify band maxima.
  std::vector<int32_t> f(size_t(1)<<H,0);
  for(auto pattern:patterns)f[pattern]++;
  for(size_t width=1;width<f.size();width<<=1)
   for(size_t i=0;i<f.size();i+=2*width)
    for(size_t j=i;j<i+width;j++){int32_t a=f[j],b=f[j+width];f[j]=a+b;f[j+width]=a-b;}
  need(f[0]==n,"constant coefficient is actual label population");
  for(size_t T=1;T<f.size();T++){
   int64_t square=int64_t(f[T])*f[T],denominator=h*n;
   need(square<=4*denominator,"nonconstant native character bound");
   int i=63-__builtin_clzll(T),t=std::get<0>(item.first);
   int band=i<t/4?0:(i>=H-h/4?2:1);
   if(square*peaks[band].denominator>peaks[band].square*denominator)
    peaks[band]={square,denominator,T};
  }
  transformed++;
 }
 const int64_t numerators[3][3]={{4,324,900},{81,289,2025},{1600,5776,27556}};
 const int64_t denominators[3][3]={{24,264,552},{154,238,1246},{4064,4064,15424}};
 int row=(h-12)/2;
 for(int band=0;band<3;band++){
  need(peaks[band].square*denominators[row][band]==
       numerators[row][band]*peaks[band].denominator,"reported exact band maximum");
  printf("band=%d square=%lld denominator=%lld mask=%llu degree=%d\n",band,
         (long long)peaks[band].square,(long long)peaks[band].denominator,
         (unsigned long long)peaks[band].mask,__builtin_popcountll(peaks[band].mask));
 }
 printf("h=%d originals=%d families=%d,%d labels=%zu Hmax=%d trivial=%d transformed=%d: every nonempty character certified\n",
        h,total,family[0],family[1],labels.size(),maximumH,trivial,transformed);
}
