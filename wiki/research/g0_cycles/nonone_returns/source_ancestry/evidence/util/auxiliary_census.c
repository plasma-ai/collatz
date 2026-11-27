/* Exact minimum census, with overflow and incomplete-search guards. */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128;
static u128 peak=0;
static u128 next(u128 n,int *v){
  if(n>~(u128)0/3){fputs("OVERFLOW GUARD\n",stderr);exit(2);}
  u128 q=3*n-17;
  if(q>peak)peak=q;
  *v=0;
  while(!(q&1)){q>>=1;(*v)++;}
  return q;
}
static void print128(u128 n){
  char buf[50];int k=0;
  do{buf[k++]=(char)('0'+n%10);n/=10;}while(n);
  while(k)putchar(buf[--k]);
}
int main(int argc,char **argv){
  if(argc!=2)return 2;
  unsigned long long B=strtoull(argv[1],0,10),maxsteps=0,escaped65=0,cycles=0;
  /* The only early absorbing certificate is checked independently here. */
  u128 n=65;int expected[4]={1,1,1,3};
  for(int i=0;i<4;i++){int v;n=next(n,&v);if(v!=expected[i])return 2;}
  if(n!=65)return 2;
  for(unsigned long long s=7;s<=B;s+=2){
    n=s;unsigned long long st=0;
    for(;;){
      int v;n=next(n,&v);st++;
      if(n==s){
        printf("CYCLE min=%llu len=%llu word=",s,st);cycles++;
        u128 m=s;for(unsigned long long i=0;i<st;i++){m=next(m,&v);printf("%d",v);}
        putchar('\n');fflush(stdout);break;
      }
      if(n<s)break;
      if(s<65&&n==65){escaped65++;break;}
      if(st>=20000){fprintf(stderr,"INCOMPLETE start=%llu\n",s);return 2;}
    }
    if(st>maxsteps)maxsteps=st;
  }
  printf("DONE B=%llu cycles=%llu certified_65_entrances=%llu maxsteps=%llu peak_numerator=",
         B,cycles,escaped65,maxsteps);print128(peak);putchar('\n');
  return 0;
}
