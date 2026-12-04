#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using I=__int128_t;
struct Path{uint64_t end; int total; bool ok;};
Path path(uint64_t x,int t){
 int E=0;
 for(int i=0;i<t;++i){
  if(x>(UINT64_MAX-1)/3){std::cerr<<"arithmetic overflow\n";std::exit(3);}
  uint64_t z=3*x+1;int e=__builtin_ctzll(z);x=z>>e;E+=e;
  if(x<=1)return {x,E,false};
 }
 return {x,E,true};
}
void out(I x){if(x<0){std::cout<<'-';x=-x;}if(x>=10)out(x/10);std::cout<<char('0'+x%10);}
int main(int argc,char**argv){
 if(argc!=3)return 2;
 uint64_t N=std::strtoull(argv[1],nullptr,10);int J=std::atoi(argv[2]);
 std::vector<int> ts={5,17,29,41,63,101,147};
 uint64_t tested=0,hits=0,revs=0;
 for(int t:ts){
  uint64_t nt=0,nh=0,nr=0;
  for(uint64_t x=3;x<=N;x+=2){
   Path p=path(x,t);if(!p.ok)continue;
   for(int j=-J;j<=J;++j){
    if(!j)continue;I yy=I(p.end)-2*j;if(yy<=1||yy>UINT64_MAX)continue;
    Path q=path(uint64_t(yy),t);if(!q.ok)continue;++nt;
    int dh=p.total-q.total;if(dh<=0||dh%2)continue;
    // |x-q.end|<2^64; a nonzero j makes H>=63 impossible in this exact equation.
    if(dh/2>=63)continue;
    int H=dh/2,a=(p.total+q.total)/2;I L=I(1)<<H;
    if(I(x)-q.end!=2*L*j)continue;
    if(I(x)+L*yy!=L*p.end+q.end){std::cerr<<"seam identity\n";return 4;}
    I k=I(x)-L*p.end,delta=2*L*j;
    bool rev=(k<0?-k:k)>(delta<0?-delta:delta);++nh;nr+=rev;
    std::cout<<"HIT t="<<t<<" a="<<a<<" H="<<H<<" j="<<j<<" x="<<x<<" y=";out(yy);
    std::cout<<" xt="<<p.end<<" yt="<<q.end<<" k=";out(k);std::cout<<" delta=";out(delta);
    std::cout<<" reversal="<<rev<<'\n';
   }
  }
  tested+=nt;hits+=nh;revs+=nr;
  std::cout<<"CELL t="<<t<<" starts_cap="<<N<<" kick_cap="<<J<<" tests="<<nt<<" hits="<<nh<<" reversals="<<nr<<std::endl;
 }
 std::cout<<"TOTAL tests="<<tested<<" hits="<<hits<<" reversals="<<revs<<std::endl;
 return 0;
}
