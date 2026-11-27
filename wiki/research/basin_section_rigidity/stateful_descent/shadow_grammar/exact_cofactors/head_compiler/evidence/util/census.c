/* Same-unit first returns through at most KMAX raw rows, all boundary x0 < N.
   S(x)=(3x+1)/2 odd, 3x/4 on 0 mod 4, (x-2)/4 on 2 mod 4.  z=x+3=w 2^L 3^K. */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128;
static u128 S(u128 x){ if(x&1) return (3*x+1)/2; if((x&3)==0) return 3*x/4; return (x-2)/4; }
static void fac(u128 z, u128 *w, int *L, int *K){ int l=0,k=0; while(!(z&1)){z>>=1;l++;} while(z%3==0){z/=3;k++;} *w=z;*L=l;*K=k; }
int main(int argc, char **argv){
  if(argc != 3){ fprintf(stderr,"expected N and KMAX\n"); return 1; }
  unsigned long long N = strtoull(argv[1],0,10); int KMAX = atoi(argv[2]);
  if(N < 2 || N > 2393449200ULL || KMAX < 1 || KMAX > 10){
    fprintf(stderr,"outside the certified arithmetic domain\n"); return 1;
  }
  long long cnt[64]={0}, inc[64]={0}, lower[64]={0}; long long noret=0;
  for(unsigned long long x0=1; x0<N; x0++){
    u128 z0=(u128)x0+3; if(((z0&7)==0)) continue;   /* boundary: v2(z0)<=2 */
    u128 w0; int L0,K0; fac(z0,&w0,&L0,&K0);
    u128 x=x0; int rows=0;
    for(;;){
      u128 z=x+3; int L=0; u128 t=z; while(!(t&1)){t>>=1;L++;}
      if(L>=3){ x=S(S(x)); continue; }
      x = (L==2)? S(S(x)) : S(x); rows++;
      u128 w; int L1,K1; fac(x+3,&w,&L1,&K1);
      if(w<=w0){
        if(w==w0){ cnt[rows]++; int W0=2*L0+3*K0, W1=2*L1+3*K1;
          if(W1>=W0){ inc[rows]++; printf("INC x0=%llu rows=%d w=%llu W %d->%d\n",x0,rows,(unsigned long long)w0,W0,W1);} }
        else lower[rows]++;
        break;
      }
      if(rows>=KMAX){ noret++; break; }
    }
  }
  printf("N=%llu KMAX=%d\n",N,KMAX);
  for(int k=1;k<=KMAX;k++) printf("k=%d same-unit first returns=%lld nondecreasing W=%lld lower-unit=%lld\n",k,cnt[k],inc[k],lower[k]);
  printf("no return within KMAX rows: %lld\n",noret);
  return 0;
}
