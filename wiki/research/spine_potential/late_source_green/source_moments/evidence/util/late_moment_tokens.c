/* Complete H=21,22 source bands, retaining every age-six survivor. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
static uint64_t win(uint64_t x,unsigned *t,unsigned *o){
  unsigned h=63-__builtin_clzll(x);if(!h)h=1;*t=h;*o=0;
  for(unsigned j=0;j<h;j++){if(x&1){if(x>(UINT64_MAX-1)/3)exit(1);x=(3*x+1)/2;(*o)++;}else x/=2;}
  return x;
}
int main(void){for(unsigned H=21;H<=22;H++){
  unsigned count=0;
  for(uint64_t z=1ULL<<H;z<1ULL<<(H+1);z++){
    uint64_t x=z;unsigned t=0,o=0,g=0;
    while(g<6&&x>z/2){unsigned h,j;x=win(x,&h,&j);t+=h;o+=j;g++;}
    if(x<=z/2)continue;
    unsigned h,j;uint64_t y=win(x,&h,&j);count++;
    printf("TOKEN %u %llu %u %u %llu %u %u %llu %d\n",H,(unsigned long long)z,t,o,(unsigned long long)x,t+h,o+j,(unsigned long long)y,y>z/2);
  }
  printf("COUNT %u %u\n",H,count);
}return 0;}
