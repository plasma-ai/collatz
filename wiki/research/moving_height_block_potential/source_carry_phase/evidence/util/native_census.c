/* Native complete census of moving-height block survival at one height h.
   For every odd x in [2^h,2^(h+1)), iterate the actual block map B
   (accelerated odd map, block from y ends when accumulated valuation first
   exceeds floor(log2 y), or at 1) and record d(x)=first j with B^j(x)<x.
   Output: N_j=#{d>j}, W_j=sum_{d>j} sqrt(B^j(x)/x), j=0..JMAX; max d and argmax.
   Exact integer arithmetic (unsigned __int128); an odd-edge input >=2^120 aborts. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef unsigned __int128 u128;
#define JMAX 40
static int bitlen(u128 y){ int b=0; while(y>>b) b++; return b; }
static u128 block(u128 y){
  if(y==1) return 1;
  int H=bitlen(y)-1; int A=0; u128 n=y;
  for(;;){
    if((n>>120)!=0){ fprintf(stderr,"overflow\n"); exit(3); }
    n=3*n+1; int v=0; while(!(n&1)){ n>>=1; v++; }
    A+=v;
    if(n==1 || A>H) return n;
  }
}
int main(int argc,char**argv){
  if(argc!=2){ fprintf(stderr,"usage: native_census HEIGHT\n"); return 2; }
  char *end=NULL; long parsed=strtol(argv[1],&end,10);
  if(*end || parsed<1 || parsed>40){ fprintf(stderr,"HEIGHT must be 1..40\n"); return 2; }
  int h=(int)parsed;
  uint64_t lo=(uint64_t)1<<h, hi=(uint64_t)1<<(h+1);
  static uint64_t N[JMAX+2]; static long double W[JMAX+2];
  int dmax=0; uint64_t arg=0; uint64_t capped=0;
  for(uint64_t x=lo+1; x<hi; x+=2){
    u128 y=x; int j=0;
    N[0]++; W[0]+=1.0L;
    while(1){
      if(j==JMAX){ capped++; break; }
      y=block(y); j++;
      if(y<(u128)x) break;
      N[j]++; W[j]+=sqrtl((long double)y/(long double)x);
    }
    if(j>dmax){dmax=j; arg=x;}
#ifdef DUMP
    if(j>=DUMP) fprintf(stderr,"%llu %d\n",(unsigned long long)x,j);
#endif
  }
  printf("{\"h\":%d,\"dmax\":%d,\"argmax\":%llu,\"capped\":%llu,\"N\":[",h,dmax,(unsigned long long)arg,(unsigned long long)capped);
  for(int j=0;j<=JMAX;j++) printf("%s%llu",j?",":"",(unsigned long long)N[j]);
  printf("],\"W\":[");
  for(int j=0;j<=JMAX;j++) printf("%s%.12Le",j?",":"",W[j]);
  printf("]}\n");
  return 0;
}
