/* Finite test of the low-digit mechanism.
 * d = 2^H-1 (H odd, three-free).  Seed union S(d): for odd v, 0<3v<d,
 * start oddpart(d-3v), iterate Y -> oddpart(3Y+d) until a visited state.
 * Record every lambda-hit (v2(3Y+d)>H): its high block Y/2^(2H), the
 * eligibility ratio 3s/d, the maximum state, and |S(d)|.
 * Exact 128-bit arithmetic; aborts on overflow or table exhaustion. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static u128 *tab; static size_t cap, cnt;
static size_t hsh(u128 x){ uint64_t a=(uint64_t)x, b=(uint64_t)(x>>64);
  a^=b*0x9E3779B97F4A7C15ULL; a^=a>>31; a*=0xBF58476D1CE4E5B9ULL; a^=a>>29; return (size_t)a; }
static int ins(u128 x){ size_t i=hsh(x)&(cap-1); while(tab[i]){ if(tab[i]==x) return 0; i=(i+1)&(cap-1);}
  tab[i]=x; if(++cnt*2>cap){ fprintf(stderr,"table full\n"); exit(2);} return 1; }
int main(int argc,char**argv){
  if(argc!=3){fprintf(stderr,"usage: lambda_hits H log2_capacity\n");return 2;}
  char *end1, *end2;
  long parsed_h=strtol(argv[1],&end1,10), parsed_lg=strtol(argv[2],&end2,10);
  if(*end1 || *end2 || parsed_h<5 || parsed_h>21 || !(parsed_h&1)
     || parsed_lg<1 || parsed_lg>24){fprintf(stderr,"unsupported domain\n");return 2;}
  int H=(int)parsed_h, lg=(int)parsed_lg;
  u128 d=((u128)1<<H)-1; cap=(size_t)1<<lg;
  tab=calloc(cap,sizeof(u128)); if(!tab){fprintf(stderr,"alloc\n");return 2;}
  u128 maxY=0; long hits=0; double maxhi=0, maxrat=0; int maxval=0; long elig=0;
  u128 lim=((u128)1)<<120;
  for(u128 v=1; 3*v<d; v+=2){
    u128 Y=d-3*v; while(!(Y&1)) Y>>=1;
    while(ins(Y)){
      if(Y>maxY) maxY=Y;
      if(Y>lim){fprintf(stderr,"overflow\n");return 2;}
      u128 n=3*Y+d; int k=0; while(!(n&1)){n>>=1;k++;}
      if(k>H){ hits++; double hi=(double)Y/((double)d*(double)d); double rat=3.0*(double)n/(double)d;
        if(hi>maxhi) maxhi=hi; if(rat>maxrat) maxrat=rat; if(k>maxval) maxval=k; if(3*n>=d) elig++; }
      Y=n;
    }
  }
  printf("H %d d %llu S %zu maxY/d^2 %.4g lambda_hits %ld max_val %d max_Y/d^2_at_hit %.4g max_3s/d_at_hit %.4g eligible_hits %ld\n",
    H,(unsigned long long)d,cnt,(double)maxY/((double)d*(double)d),hits,maxval,maxhi,maxrat,elig);
  return 0; }
