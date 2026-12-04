#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
using U=unsigned __int128; using Z=uint64_t;
U p3[81];
void need(bool b,const char*s){if(!b)throw std::runtime_error(s);}
int bits(U x){Z hi=x>>64;return hi?128-__builtin_clzll(hi):(x?64-__builtin_clzll((Z)x):0);}
int v2(U x){need(x>0,"valuation argument");Z lo=x;return lo?__builtin_ctzll(lo):64+__builtin_ctzll((Z)(x>>64));}
std::string dec(U x){if(!x)return "0";std::string s;while(x){s.push_back('0'+x%10);x/=10;}std::reverse(s.begin(),s.end());return s;}
int main(int argc,char**argv){
 need(argc==4,"h sign output");int h=std::stoi(argv[1]),sgn=std::stoi(argv[2]);need(h>=3&&h<=24,"bounded census");need(sgn==1||sgn==-1,"sign");
 p3[0]=1;for(int j=1;j<=80;j++)p3[j]=3*p3[j-1];
 std::ofstream f(argv[3]);need(bool(f),"output");Z N=0,fam[2]={0,0};const U eps=U(1)<<44;
 for(Z x=(Z(1)<<h)+1;x<(Z(1)<<(h+1));x+=2){
  U y=x;int t=0,A=0,last=0;U C=0;
  while(A<=h){U v=sgn==1?3*y+1:3*y-1;int a=v2(v);C=3*C+(U(1)<<A);last=A;A+=a;t++;y=v>>a;}
  need((y<<A)==(sgn==1?p3[t]*x+C:p3[t]*x-C),"full first carry");
  int k=t-(last==h);
  if(!(100*k<99*h&&(eps+1)*p3[k+1]>(U(1)<<(h+45))))continue;
  if((eps+1)*p3[t]<eps*(U(1)<<A))continue;
  int H=bits(p3[t]*x)-1-A;if(H<h)continue;
  U n=x;Z word=0;int kk=0;for(int j=0;j<h;j++){int b=n&1;word|=Z(b)<<j;kk+=b;n=b?(sgn==1?(3*n+1)/2:(3*n-1)/2):n/2;}
  need(kk==k,"first-h count");need(bits(y)<=63&&H<64,"export scope");
  U z=(sgn==1?3*y+1:3*y-1)/2;Z suffix=0;U CC=3*C+(U(1)<<A);int T=t+1,AA=A+1;
  for(int j=0;j<H;j++){int b=z&1;suffix|=Z(b)<<j;if(b){CC=3*CC+(U(1)<<AA);T++;}AA++;z=b?(sgn==1?(3*z+1)/2:(3*z-1)/2):z/2;need((z<<AA)==(sgn==1?p3[T]*x+CC:p3[T]*x-CC),"full second carry");}
  f<<x<<'\t'<<word<<'\t'<<Z(y)<<'\t'<<k<<'\t'<<t<<'\t'<<A<<'\t'<<H<<'\t'<<dec(C)<<'\t'<<suffix<<'\n';N++;fam[t-k]++;
 }
 std::cout<<"h="<<h<<" sign="<<sgn<<" N="<<N<<" families="<<fam[0]<<","<<fam[1]<<std::endl;
}
