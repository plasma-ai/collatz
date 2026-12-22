// Realized units on each low digit using four marks.
#include <cstdio>
#include <vector>
#include <cassert>
#ifdef NDEBUG
#error Assertions required.
#endif

int main() {
    constexpr int M=14348907;
    std::vector<unsigned char> hit(M);
    int p[250], n[3]={};
    p[0]=1;
    for(int j=1;j<250;j++)p[j]=2*p[j-1]%M;
    for(int a=0;a<250;a++) {
        for(int b=0;b<a;b++) {
            int t=(p[a]+3*p[b])%M;
            for(int c=0;c<b;c++) {
                int u=(t+9*p[c])%M;
                for(int d=0;d<c;d++) {
                    int v=(u+27*p[d])%M;
                    if(!hit[v]) {
                        hit[v]=1;
                        n[v%3]++;
                    }
                }
            }
        }
        if((a+1+246)%31==0&&a+1>=126)printf("%d %d %d\n",a+1,n[1],n[2]);
    }
    assert(n[1]==M/3&&n[2]==M/3);
}
