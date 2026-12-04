#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
using U=unsigned __int128;
int val(U x){int n=0;while(!(x&1)){x>>=1;++n;}return n;}
void out(U x){if(x>=10)out(x/10);std::cout<<char('0'+x%10);}
int main(int argc,char**argv){
 const uint64_t ymax=argc>1?std::strtoull(argv[1],nullptr,10):10001;
 const int Hmax=argc>2?std::atoi(argv[2]):10, Tmax=argc>3?std::atoi(argv[3]):151;
 uint64_t pairs=0,seams=0,revs=0,steps=0,guarded=0,capped=0;
 for(int H=3;H<=Hmax;++H){U L=U(1)<<H;
  for(uint64_t y=3;y<=ymax;y+=2)for(uint64_t u=1;U(3)*u+1<L;u+=2){
   U x=L*y+u,S=x+L*y,xx=x,yy=y;int Ex=0,Ey=0;++pairs;
   int t=0;
   for(t=1;t<=Tmax;++t){
    if(xx>((U(1)<<(126-Hmax))-1)/3 || yy>((U(1)<<(126-Hmax))-1)/3){++guarded;break;}
    U nx=3*xx+1,ny=3*yy+1;int ex=val(nx),ey=val(ny);xx=nx>>ex;yy=ny>>ey;Ex+=ex;Ey+=ey;++steps;
    if(xx==1||yy==1)break;
    if((t&1)&&Ex-Ey==2*H&&L*xx+yy==S){
     ++seams;bool rev=(L*xx<yy);revs+=rev;
     std::cout<<"SEAM H="<<H<<" t="<<t<<" a="<<(Ex+Ey)/2<<" x=";out(x);std::cout<<" y="<<y<<" xt=";out(xx);std::cout<<" yt=";out(yy);std::cout<<" reversal="<<rev<<"\n";
    }
   }
   if(t>Tmax)++capped;
  }
  std::cout<<"H="<<H<<" pairs="<<pairs<<" steps="<<steps<<" seams="<<seams<<" reversals="<<revs<<" overflow_guards="<<guarded<<" capped="<<capped<<std::endl;
 }
 return guarded?2:(revs?1:0);
}
