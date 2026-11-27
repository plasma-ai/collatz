/* Complete all-output statistics on the 5 <= d <= 100000 domain.
   Complete seed closure, all-output valuation versus doubled order.
   Arithmetic/cap failure is inconclusive and exits nonzero. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
static int ct(u128 x) { uint64_t a=(uint64_t)x; return a?__builtin_ctzll(a):64+__builtin_ctzll((uint64_t)(x>>64)); }
static void print128(u128 x) { char s[80]; int n=0; do {s[n++]='0'+x%10;x/=10;}while(x); while(n)putchar(s[--n]); }
static uint64_t mix(uint64_t x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
static int split(uint64_t d){for(uint64_t p=3;p*p<=d;p+=2)if(d%p==0){if(p%4!=1)return 0;while(d%p==0)d/=p;}return d==1||d%4==1;}
int main(void) {
  const uint64_t limit=1ULL<<20;
  const size_t words=(limit/3+65)/64;
  uint64_t *seen=calloc(words,sizeof(*seen));
  const uint64_t cap=1ULL<<20;
  u128 *high=calloc(cap,sizeof(*high));
  uint32_t *epoch=calloc(cap,sizeof(*epoch));
  if(!seen||!high||!epoch)return 2;
  unsigned count=0,maxgamma=0,firstgamma=0,exceptions=0,minslack=1000,slackd=0;
  unsigned split_count=0,split_max=0,split_margin=1000,split_margin_d=0;
  uint64_t total=0;
  u128 largest=0;
  for(uint64_t d=5;d<=100000;d+=2) {
    if(d%3==0)continue;
    memset(seen,0,words*sizeof(*seen));
    uint64_t highcount=0;
    unsigned gamma=0;uint64_t seedbest=0;u128 Ybest=0;
    uint64_t v=1;unsigned order=0;
    for(unsigned k=1;k<=64;k++){v=2*v%d;if(v==1){order=k;break;}}
    /* If no order was found, it is >=65, while an accepted numerator is
       <2^127, so its valuation cannot exceed126. */
    for(uint64_t seed=1;3*seed<d;seed+=2) {
      u128 x=d-3*seed; x >>= ct(x);
      while(1) {
        if(x%3==0){fprintf(stderr,"ternary invariant\n");return 3;}
        if(x<limit) {
          uint64_t b=(uint64_t)x/3,w=b>>6,mask=1ULL<<(b&63);
          if(seen[w]&mask)break;
          seen[w]|=mask;
        } else {
          uint64_t k=mix((uint64_t)x ^ mix((uint64_t)(x>>64)))&(cap-1);
          while(epoch[k]==count+1 && high[k]!=x)k=(k+1)&(cap-1);
          if(epoch[k]==count+1)break;
          if(++highcount>cap/2){fprintf(stderr,"unresolved vertex cap d=%llu\n",(unsigned long long)d);return 4;}
          epoch[k]=count+1; high[k]=x;
        }
        if(x>=((u128)1<<125)){fprintf(stderr,"overflow refusal\n");return 5;}
        if(x>largest)largest=x;
        u128 num=3*x+d;unsigned e=ct(num);
        if(e>gamma){gamma=e;seedbest=seed;Ybest=x;}
        x=num>>e;total++;
      }
    }
    count++;
    if(gamma>maxgamma){maxgamma=gamma;firstgamma=d;}
    if(order && 2*order+1-gamma<minslack){minslack=2*order+1-gamma;slackd=d;}
    if(order && gamma>2*order+1) {
      printf("U2 FAILURE d=%llu order=%u gamma=%u seed=%llu Y=",(unsigned long long)d,order,gamma,(unsigned long long)seedbest);print128(Ybest);puts("");return 6;
    }
    if(order && gamma>order+1){
      exceptions++;printf("single_order_failure d=%llu order=%u Gamma=%u seed=%llu Y=",(unsigned long long)d,order,gamma,(unsigned long long)seedbest);print128(Ybest);puts("");
    }
    if(split(d)){
      split_count++;if(gamma>split_max)split_max=gamma;
      unsigned lower_order=order?order:65;
      if(gamma>lower_order+1){fprintf(stderr,"split supplier failure d=%llu\n",(unsigned long long)d);return 8;}
      if(lower_order+1-gamma<split_margin){split_margin=lower_order+1-gamma;split_margin_d=d;}
    }
    if(count%5000==0){printf("closed=%u d=%llu\n",count,(unsigned long long)d);fflush(stdout);}
  }
  printf("complete=%u maxGamma=%u first=%u single_order_failures=%u minimum_U2_slack=%u at_d=%u computed_steps=%llu largest_Y=",count,maxgamma,firstgamma,exceptions,minslack,slackd,(unsigned long long)total);print128(largest);puts("");
  printf("split_denominators=%u maxGamma=%u single_order_plus_one_minimum_slack=%u at_d=%u\n",split_count,split_max,split_margin,split_margin_d);
  free(seen);free(high);free(epoch);return count==33332?0:7;
}
