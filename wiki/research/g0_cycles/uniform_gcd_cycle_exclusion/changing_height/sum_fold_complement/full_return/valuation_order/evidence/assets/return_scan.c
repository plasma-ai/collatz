/* Lambda(d) for odd d prime to 3: max v2(3Y+d) over Y in S(d) with 3*oddpart(3Y+d) >= d.
   All points of S(d) are prime to 3; bitmap index Y/3 for Y = +-1 mod 6, Y < 2^bbits.
   Larger Y are followed without marking. Termination certifies closure of S(d).
   usage: lam2 d bbits */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
static int ctz128(u128 x){ uint64_t lo=(uint64_t)x; if(lo) return __builtin_ctzll(lo); return 64+__builtin_ctzll((uint64_t)(x>>64)); }
static void pr(u128 x, char*buf){ char t[64]; int n=0; if(!x){strcpy(buf,"0");return;} while(x){t[n++]='0'+(int)(x%10); x/=10;} for(int i=0;i<n;i++) buf[i]=t[n-1-i]; buf[n]=0; }
int main(int argc,char**argv){
  uint64_t d=strtoull(argv[1],0,10); int bb=atoi(argv[2]); int H=atoi(argv[3]);
  if(d%2==0||d%3==0){fprintf(stderr,"d must be prime to 6\n");return 1;}
  uint64_t B=1ULL<<bb; uint64_t nbits=B/3+2, nwords=nbits/64+1;
  uint64_t *bm=calloc(nwords,8); if(!bm){fprintf(stderr,"alloc\n");return 2;}
  int lam=-1, allv=0; u128 lamY=0, ymax=0; uint64_t visited=0, steps=0, bigsteps=0; u128 maxnum=((u128)1)<<125;
  long long hist[130]; memset(hist,0,sizeof hist);
  for(uint64_t v=1; 3*v<d; v+=2){
    uint64_t n0=d-3*v; u128 Y = n0>>__builtin_ctzll(n0);
    uint64_t exc=0;
    for(;;){
      if(Y%3==0){fprintf(stderr,"point divisible by 3\n");return 5;}
      if(Y<B){ uint64_t i=(uint64_t)(Y/3); uint64_t w=i>>6, b=1ULL<<(i&63); if(bm[w]&b) break; bm[w]|=b; visited++; exc=0; }
      else { exc++; bigsteps++; if(exc>2000000000ULL){fprintf(stderr,"excursion cap at seed %llu\n",(unsigned long long)v); return 3;} }
      if(Y>ymax) ymax=Y;
      if(Y>maxnum){fprintf(stderr,"overflow\n");return 4;}
      u128 num=3*Y+(u128)d; int e=ctz128(num); u128 s=num>>e; steps++;
      if(e>allv) allv=e;
      if(e>H){ char ybuf[64],sbuf[64]; pr(Y,ybuf); pr(s,sbuf); printf("high H=%d v=%llu y=%s e=%d s=%s seed_bound=%d\n", H,(unsigned long long)v,ybuf,e,sbuf,s<=v); fflush(stdout); if(s>v){fprintf(stderr,"seed comparison fails\n");return 6;} }
      if(3*s>=(u128)d){ hist[e]++; if(e>lam){lam=e; lamY=Y;} }
      Y=s;
    }
  }
  char b1[64],b2[64]; pr(lamY,b1); pr(ymax,b2);
  printf("d=%llu Lambda=%d at Y=%s allv=%d ymax=%s visited_small=%llu steps=%llu bigsteps=%llu\n",(unsigned long long)d,lam,b1,allv,b2,(unsigned long long)visited,(unsigned long long)steps,(unsigned long long)bigsteps);
  printf("eligible valuation histogram:");
  for(int e=1;e<130;e++) if(hist[e]) printf(" %d:%lld",e,hist[e]);
  printf("\n"); fflush(stdout);
  return 0;
}
