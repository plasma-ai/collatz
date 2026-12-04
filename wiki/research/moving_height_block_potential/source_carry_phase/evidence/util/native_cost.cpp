// Exact census of native cells. All decisions and radicand comparisons are integer.
// Costs are exported as histograms for independent rational radical enclosures.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <tuple>
#include <unordered_map>
using U = unsigned __int128;
using Z = uint64_t;
U p3[81];
void need(bool b,const char* s){if(!b) throw std::runtime_error(s);}
int bits(U x){Z hi=x>>64;return hi?128-__builtin_clzll(hi):(x?64-__builtin_clzll((Z)x):0);}
int v2(U x){need(x!=0,"positive valuation argument");Z lo=x;return lo?__builtin_ctzll(lo):64+__builtin_ctzll((Z)(x>>64));}
std::string dec(U x){if(!x)return "0";std::string s;while(x){s.push_back('0'+x%10);x/=10;}std::reverse(s.begin(),s.end());return s;}
struct Block{U y;int t,A,last;};
Block raw(U x,int H){int t=0,A=0,last=0;while(A<=H){need(bits(x)<125,"raw multiply overflow");U w=3*x+1;int v=v2(w);last=A;A+=v;t++;x=w>>v;}return{x,t,A,last};}
bool gt(int p,int q,int r,int s){
 if(p==r)return q<s;
 int dp=p-r,dq=q-s;
 if(dp>0){if(dq<=0)return true;if(dq>=128)return false;return p3[dp]>(U(1)<<dq);}
 if(dq>=0)return false;if(-dq>=128)return true;return(U(1)<<(-dq))>p3[-dp];
}
U root(U n){ // Exact integer square root, restoring algorithm.
 U res=0,bit=U(1)<<126;while(bit>n)bit>>=2;
 while(bit){if(n>=res+bit){n-=res+bit;res=(res>>1)+bit;}else res>>=1;bit>>=2;}return res;
}
struct Cell{Z n=0,pos=0;int p=-1,q=0;U rlo=0;};
struct Hash{size_t operator()(Z x)const{x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}};
int main(int argc,char**argv){
 need(argc==5||argc==6,"usage: native_cost h ell m output-prefix [reveal]");
 bool reveal=argc==6;need(!reveal||std::string(argv[5])=="reveal","unknown mode");
 int h=std::stoi(argv[1]),ell=std::stoi(argv[2]),mesh=std::stoi(argv[3]);std::string out=argv[4];
 need(4<=h&&h<=28&&1<=ell&&ell<=h&&ell<=4&&0<=mesh&&mesh<=8,"bounded integer implementation");
 p3[0]=1;for(int i=1;i<=80;i++)p3[i]=p3[i-1]*3;
 // For P<=80 epsilon does not change the guarded floor logarithm.
 // The Python checker verifies this exact premise before accepting these files.
 const U eps=U(1)<<44;
 std::unordered_map<Z,Cell,Hash> cells;cells.reserve(1<<18);
 std::map<std::pair<int,int>,Z> native,cost;
 std::map<std::tuple<int,int,int>,Z> reference;
 std::map<Z,int64_t> increments;
 Z N=0,fam[2]={0,0};
 for(Z x=(Z(1)<<h)+1;x<(Z(1)<<(h+1));x+=2){
  auto b=raw(x,h);int t=b.t,A=b.A,k=t-(b.last==h);
  if(!(100*k<99*h && (eps+1)*p3[k+1]>(U(1)<<(h+45))))continue;
  if((eps+1)*p3[t]<eps*(U(1)<<A))continue;
  int H=bits(p3[t]*x)-1-A;if(H<h)continue;
  need(t<64&&A<64&&k<64&&H<64,"key field overflow");
  N++;fam[t-k]++;reference[{t,A,H}]++;
  auto c=raw(b.y,H);int P=t+c.t,Q=A+c.A;
  need(P<=80,"power table scope");bool pos=(bits(p3[P])-1>=Q);
  if(pos)native[{P,Q}]++;
  if(reveal){U v=(3*b.y+1)/2;int w=0;
   for(int r=1;r<=H;r++){
    bool bit=v&1;int pp=t+w,qq=A+r-1,kk=H-r+1;
    need(r<64&&pp<128&&qq<128&&kk<64,"reveal key field overflow");
    Z rk=r|(Z(pp)<<6)|(Z(qq)<<13)|(Z(kk)<<20);
    increments[rk]+=bit?1:-1;w+=bit;v=bit?(3*v+1)/2:v/2;
   }
   need(1+w==c.t,"second proper odd count");
  }
  U n=x,C=0;int Cs=0;
  for(int i=0;i<h;i++){
   bool odd=n&1;
   if(i<h-ell){if(odd)C=3*C+(U(1)<<i);}
   else if(odd)Cs=3*Cs+(1<<(i-(h-ell)));
   n=odd?(3*n+1)/2:n/2;
  }
  U bk=(C<<mesh)>>(h-ell);need(bits(bk)<=32,"bucket field overflow");
  Z key=k|(Z(t)<<6)|(Z(A)<<12)|(Z(H)<<18)|(Z(Cs%int(p3[ell]))<<24)|(Z(bk)<<31);
  Cell &z=cells[key];z.n++;
  if(pos){
   z.pos++;
   if(z.p<0||gt(P,Q,z.p,z.q)){z.p=P;z.q=Q;}
   need(Q>=24||bits(p3[P])+24-Q<=128,"radicand shift overflow");
   U r=Q>=152?0:(Q>=24?p3[P]>>(Q-24):p3[P]<<(24-Q));
   need(bits(z.rlo)+1<128,"moment accumulator overflow");z.rlo+=r;
  }
 }
 U c2lo=0,c2hi=0;Z positivecells=0;
 for(auto &[key,z]:cells){if(!z.pos)continue;positivecells++;
  cost[{z.p,z.q}]+=z.n;
  need(bits(z.rlo+z.pos)+bits(z.n)<=128,"quadratic source norm overflow");
  c2lo+=root(U(z.n)*z.rlo);c2hi+=root(U(z.n)*(z.rlo+z.pos))+1;
 }
 std::ofstream f(out+".tsv");need(bool(f),"open census output");
 f<<"meta\t"<<h<<"\t"<<ell<<"\t"<<mesh<<"\t"<<N<<"\t"<<fam[0]<<"\t"<<fam[1]<<"\t"<<cells.size()<<"\t"<<positivecells<<"\n";
 for(auto &[pq,n]:native)f<<"native\t"<<pq.first<<"\t"<<pq.second<<"\t"<<n<<"\n";
 for(auto &[pq,n]:cost)f<<"max\t"<<pq.first<<"\t"<<pq.second<<"\t"<<n<<"\n";
 for(auto &[key,n]:reference){auto[t,A,H]=key;f<<"reference\t"<<t<<"\t"<<A<<"\t"<<H<<"\t"<<n<<"\n";}
 f<<"quadratic\t"<<dec(c2lo)<<"\t"<<dec(c2hi)<<"\t4096\n";
 if(reveal){std::ofstream g(out+"_reveal.tsv");need(bool(g),"open reveal output");
  for(auto &[key,n]:increments)if(n)g<<(key&63)<<"\t"<<((key>>6)&127)<<"\t"<<((key>>13)&127)<<"\t"<<((key>>20)&63)<<"\t"<<n<<"\n";
 }
 std::cout<<"h="<<h<<" partition="<<ell<<","<<mesh<<" native="<<N<<" families="<<fam[0]<<","<<fam[1]<<" cells="<<cells.size()<<" positive_cells="<<positivecells<<"\n";
}
