// Exact finite first test for G(n)=2*bitlength(n)+max_j(3*odds_j-evens_j).
// The parity window stops at one. No cycle through the terminal state is charged.
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
typedef uint64_t U;
typedef struct {int value, peak, end, last, length;} Stat;
static int H=0;
static U T(U n){return n&1 ? (3*n+1)/2 : n/2;}
static Stat stats(U n){
  Stat s={0,0,0,0,0};
  if(n==1)return s;
  U x=n;
  while(x){s.length++;x>>=1;}
  x=n;
  for(int j=1;j<=s.length+H;j++){
    if(x==1)break;
    s.end+=(x&1)?3:-1;
    if(s.end>=s.peak){s.peak=s.end;s.last=j;}
    x=T(x);
  }
  s.value=2*s.length+s.peak;
  return s;
}
int main(int argc,char **argv){
  U N=argc>1?strtoull(argv[1],0,10):(1ULL<<20);
  H=argc>2?atoi(argv[2]):0;
  U bad=0,increases=0,evenbad=0,farbad=0,late=0,firstfar=0,maxgapn=0;
  int maxgap=0;
  for(U n=2;n<=N;n++){
    U t=T(n);Stat a=stats(n),b=stats(t);
    if(a.last>=a.length+H-2)late++;
    if(b.value>=a.value){
      bad++; if(b.value>a.value)increases++; if(!(n&1))evenbad++;
      if(a.last<a.length+H-2){farbad++;if(!firstfar)firstfar=n;}
      if(a.length+H-a.last>maxgap){maxgap=a.length+H-a.last;maxgapn=n;}
      if(bad<=5)printf("failure n=%llu t=%llu G=%d,%d L=%d peak=%d end=%d last=%d\n",n,t,a.value,b.value,a.length,a.peak,a.end,a.last);
      if(a.peak-a.end>6){fprintf(stderr,"unexpected deficit\n");return 1;}
    }
  }
  if(evenbad){fprintf(stderr,"even lemma failed\n");return 1;}
  printf("N=%llu H=%d nondecreases=%llu increases=%llu even_failures=%llu peak_within_2=%llu nondecreases_peak_earlier=%llu first_earlier=%llu max_peak_distance=%d max_distance_n=%llu\n",N,H,bad,increases,evenbad,late,farbad,firstfar,maxgap,maxgapn);
  U witnesses[]={firstfar,maxgapn};
  for(int j=0;j<2;j++){U n=witnesses[j];Stat a=stats(n),b=stats(T(n));
    printf("witness n=%llu t=%llu G=%d,%d L=%d peak=%d end=%d last=%d\n",n,T(n),a.value,b.value,a.length,a.peak,a.end,a.last);
  }
  return 0;
}
