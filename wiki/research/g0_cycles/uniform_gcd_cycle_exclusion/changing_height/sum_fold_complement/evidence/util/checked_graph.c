/* Low-memory closure of the constant-height twisted graph.
   Seeds 1<=W<c/3 (odd) step to negative W=-k; negatives stay negative under F.
   Visited negatives with k<K are marked in a bitmap; above K walks continue
   (a per-walk step cap fails without a conclusion).
   Eligible vertices (v2(3W-c)>H) are recorded; then every reversal output's
   F rho-path is scanned for further eligible vertices (adding new ones), and
   the reversal digraph u->v (v eligible on the F-path from R(u)) is printed. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static char* p128(__int128 v){static char buf[8][64];static int k=0;char*b=buf[k++&7];char t[64];int n=0;int neg=v<0;unsigned __int128 u=neg?-(unsigned __int128)v:v;do{t[n++]='0'+(int)(u%10);u/=10;}while(u);int m=0;if(neg)b[m++]='-';while(n)b[m++]=t[--n];b[m]=0;return b;}
typedef __int128 i128; typedef __int128 i64;
static int H; static i64 c,b,K; static uint8_t *bm;
static inline int nu2(i128 n){ if(n<0)n=-n; int k=0; while(!(n&1)){n>>=1;k++;} return k; }
static inline i64 F(i64 w,int*nu){
  const i128 limit = (i128)1 << 120;
  if(w < -limit || w > limit){fprintf(stderr,"state bound exceeded; no conclusion\n");exit(4);}
  i128 n=(i128)3*w-c;
  if(!n){fprintf(stderr,"zero transition; no conclusion\n");exit(4);} int k=nu2(n); *nu=k; n/=((i128)1<<k);
  return (i64)n; }
static i64 el[4096]; static int nel;
static int addel(i64 u){ for(int i=0;i<nel;i++) if(el[i]==u) return i; if(nel>=4096){fprintf(stderr,"eligible cap; no conclusion\n");exit(6);} el[nel]=u; return nel++; }
int main(int argc,char**argv){
  if(argc!=3){fprintf(stderr,"usage: checked_graph H bitmap_multiplier\n");return 2;}
  H=atoi(argv[1]);
  if(H<1 || H>36){fprintf(stderr,"height domain\n");return 2;} i64 L=((i64)1<<H)-1; b=1;c=L; while(c%3==0){c/=3;b*=3;}
  int multiplier=atoi(argv[2]);
  if(multiplier<1 || multiplier>16){fprintf(stderr,"bitmap multiplier domain\n");return 2;}
  K = (i64)multiplier*c;  /* bitmap bound on k=-W */
  uint64_t nbits=(uint64_t)(K/2)+1; bm=calloc(nbits/8+1,1); if(!bm){fprintf(stderr,"alloc\n");return 2;}
  uint64_t marked=0, above=0;
  for(i64 r=1;3*r<c;r+=2){ int k; i64 w=F(r,&k); /* negative */
    if(k>H){ addel(r); }
    long steps=0;
    while(1){ i64 kk=-w;
      if(kk<K){ uint64_t idx=(uint64_t)(kk>>1); if(bm[idx>>3]&(1<<(idx&7))) break; bm[idx>>3]|=1<<(idx&7); marked++; }
      else { above++; if(++steps>50000000){fprintf(stderr,"long walk above K from seed %s\n",p128(r)); exit(5);} }
      int nu; i64 y=F(w,&nu); if(nu>H) addel(w); w=y; } }
  printf("H=%d c=%lld b=%lld K=%lld marked=%llu above_steps=%llu eligible_from_seeds=%d\n",H,(long long)c,(long long)b,(long long)K,(unsigned long long)marked,(unsigned long long)above,nel);
  free(bm);
  puts("arithmetic bounds passed for every seed transition");
  for(int e=0;e<nel;e++){ i64 u=el[e]; int k; i64 r=-F(u,&k); int kr=k;
    i64 power=1,lam=1,tort=r,hare=F(r,&k);
    uint64_t brent_steps=0;
    while(tort!=hare){ if(++brent_steps>100000000){fprintf(stderr,"path cap; no conclusion\n");return 7;} if(power==lam){tort=hare;power*=2;lam=0;} hare=F(hare,&k); lam++; }
    i64 mu=0; tort=r; hare=r; for(i64 i=0;i<lam;i++) hare=F(hare,&k);
    while(tort!=hare){ if(mu>=100000000){fprintf(stderr,"transient cap; no conclusion\n");return 7;} tort=F(tort,&k); hare=F(hare,&k); mu++; }
    printf("edge %d: u=%s nu=%d out=%s mu=%s lam=%s :",e,p128(u),kr,p128(r),p128(mu),p128(lam));
    i64 w=r; long long asum=0;
    for(i64 i=0;i<mu+lam;i++){ int kk; i64 y=F(w,&kk); if(kk>H){ int idx=addel(w); printf(" [v=%d step=%s asum=%lld w=%s nu=%d]",idx,p128(i),asum,p128(w),kk);} asum+=kk; w=y; }
    printf("\n"); fflush(stdout); }
  printf("total eligible=%d\n",nel); return 0; }
