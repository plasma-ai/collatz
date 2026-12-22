// Floating proposals only. Both pivot rules feed the same exact checker.
#ifdef REDUCED
#include <algorithm>
#include <vector>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <random>
using namespace std;
using V=array<double,18>;
constexpr int R=48;
int val(int j) { return 1+(j/9)+3*((j/3)%3)+9*(j%3); }
int index(int x) { return ((x%3)-1)*9+((x/3)%3)*3+(x/9); }
int rotate(int j) { int x=val(j); return index((x*14)%27); }
int from(int j) { int x=val(j); return x%3==1&&x%9!=1?index((x-1)/3)/3:-1; }

struct Solution{
 double H,L;double dual[R];
 int i[R];double v[R];
};
struct LP{
 int n;
 int m;
 vector<double> D; vector<int> idx;int row[R];
 vector<double>a;
 LP(const vector<V>& c0,const V& c,double b,const vector<double>& sval){
  n=c0.size();m=2*n+12;
  D.resize((R+1)*(m+1));idx.resize(m);a.resize(2*n+12);
  iota(idx.begin(),idx.end(),0);iota(row,row+R,m);
  for(int i=0;i<n;i++){
   for(int j=0;j<18;j++){
    ref(j,i)=ref(j+18,i+n)=c0[i][j];
   }
   a[i]=a[i+n]=sval[i];
  }
  for(int r=0;r<2;r++){
   for(int i=0;i<18;i++){
    ref(r*18+rotate(i),m)=.5*c[i];
    ref(r*18+rotate(i),2*n+6*(1-r)+i/3)=1;
    if(from(i)!=-1)ref(r*18+rotate(i),2*n+6*r+from(i))=-3*b;
   }
   for(int i=0;i<6;i++){
    ref(36+6*r+i,2*n+6*r+i)=1;
    ref(36+6*r+i,m)=.5*min({c[3*i],c[3*i+1],c[3*i+2]});
   }
  }
  for(int k=0;k<R;k++)ref(k,m)*=1.0-1.e-7*(1+(k*29)%R)/R;
 }
 double& ref(int i,int j){return D[i*(m+1)+j];}
 double profit(int j,double wH,double wL){return j>=2*n?0:a[j]*(j<n?wH:wL);}
 Solution solve(double wH,double wL){
   double* tar=&ref(R,0);
   for(int j=0;j<m;j++)tar[j]=-profit(idx[j],wH,wL);tar[m]=0;
   for(int i=0;i<R;i++){
    double k=profit(row[i],wH,wL);if(!k)continue;
    double* x=&ref(i,0);for(int j=0;j<=m;j++)tar[j]+=k*x[j];
   }
   int it=0;
   while(++it<500){
    int q=-1,r=-1;
    for(int j=0;j<m;j++)if(tar[j]<-1e-9&&(q<0||tar[j]<tar[q]))q=j;
    if(q<0)break;
    double lo=1e30;
    for(int i=0;i<R;i++){
     double v=ref(i,q);
     if(v<=1e-10)continue;
     double t=ref(i,m)/v;
     if(t<lo||(t==lo&&row[i]<(r<0?1e9:row[r])))r=i,lo=t;
    }
    if(r<0){tar[q]=0.;continue;}
    double*x=&ref(r,0),k=1/x[q];x[q]=1;
    for(int j=0;j<=m;j++)x[j]*=k;
    for(int i=0;i<=R;i++)if(i!=r){
     double*y=&ref(i,0),v=y[q];if(v==0.)continue;
     y[q]=0;for(int j=0;j<=m;j++)y[j]-=v*x[j];
    }
    swap(idx[q],row[r]);
   }
   Solution out{};
   for(int i=0;i<R;i++){
    out.i[i]=row[i];out.v[i]=ref(i,m);
    if(row[i]<n)out.H+=a[row[i]]*out.v[i];
    else if(row[i]<2*n)out.L+=a[row[i]]*out.v[i];
   }
   for(int j=0;j<m;j++)if(idx[j]>=m)out.dual[idx[j]-m]=tar[j]; return out;
 }
};

#else
#include <algorithm>
#include <vector>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <random>
using namespace std;
using V=array<double,18>;
constexpr int R=48;
int val(int j) { return 1+(j/9)+3*((j/3)%3)+9*(j%3); }
int index(int x) { return ((x%3)-1)*9+((x/3)%3)*3+(x/9); }
int rotate(int j) { int x=val(j); return index((x*14)%27); }
int from(int j) { int x=val(j); return x%3==1&&x%9!=1?index((x-1)/3)/3:-1; }

struct Solution{
 double H,L;double dual[R];
 int i[R];double v[R];
};
struct LP{
 int n;
 int m;
 vector<double> D; vector<int> idx;int row[R];
 vector<double>a;
 LP(const vector<V>& c0,const V& c,double b,const vector<double>& sval){
  n=c0.size();m=2*n+12;
  D.resize((R+1)*(m+1));idx.resize(m);a.resize(2*n+12);
  iota(idx.begin(),idx.end(),0);iota(row,row+R,m);
  for(int i=0;i<n;i++){
   for(int j=0;j<18;j++){
    ref(j,i)=ref(j+18,i+n)=c0[i][j];
   }
   a[i]=a[i+n]=sval[i];
  }
  for(int r=0;r<2;r++){
   for(int i=0;i<18;i++){
    ref(r*18+rotate(i),m)=.5*c[i];
    ref(r*18+rotate(i),2*n+6*(1-r)+i/3)=1;
    if(from(i)!=-1)ref(r*18+rotate(i),2*n+6*r+from(i))=-3*b;
   }
   for(int i=0;i<6;i++){
    ref(36+6*r+i,2*n+6*r+i)=1;
    ref(36+6*r+i,m)=.5*min({c[3*i],c[3*i+1],c[3*i+2]});
   }
  }
 }
 double& ref(int i,int j){return D[i*(m+1)+j];}
 double profit(int j,double wH,double wL){return j>=2*n?0:a[j]*(j<n?wH:wL);}
 Solution solve(double wH,double wL){
   double* tar=&ref(R,0);
   for(int j=0;j<m;j++)tar[j]=-profit(idx[j],wH,wL);tar[m]=0;
   for(int i=0;i<R;i++){
    double k=profit(row[i],wH,wL);if(!k)continue;
    double* x=&ref(i,0);for(int j=0;j<=m;j++)tar[j]+=k*x[j];
   }
   int it=0;
   while(++it<500){
    int q=-1,r=-1;
    for(int j=0;j<m;j++)if(tar[j]<-1e-9&&(q<0||tar[j]<tar[q]))q=j;
    if(q<0)break;
    double lo=1e30;
    for(int i=0;i<R;i++){
     double v=ref(i,q);
     if(v<=1e-9)continue;
     double t=ref(i,m)/v;
     if(t<lo-1e-9||(abs(t-lo)<1e-9&&row[i]<(r<0?1e9:row[r])))r=i,lo=t;
    }
    if(r<0){fprintf(stderr,"unbounded\n");abort();}
    double*x=&ref(r,0),k=1/x[q];x[q]=1;
    for(int j=0;j<=m;j++)x[j]*=k;
    for(int i=0;i<=R;i++)if(i!=r){
     double*y=&ref(i,0),v=y[q];if(abs(v)<1e-13)continue;
     y[q]=0;for(int j=0;j<=m;j++)y[j]-=v*x[j];
    }
    swap(idx[q],row[r]);
   }
   Solution out{};
   for(int i=0;i<R;i++){
    out.i[i]=row[i];out.v[i]=ref(i,m);
    if(row[i]<n)out.H+=a[row[i]]*out.v[i];
    else if(row[i]<2*n)out.L+=a[row[i]]*out.v[i];
   }
   for(int j=0;j<m;j++)if(idx[j]>=m)out.dual[idx[j]-m]=tar[j]; return out;
 }
};

#endif
#include <fstream>
using I=long long;
constexpr I B=1000000000000LL;
struct Builder {
    int n;
    double b,target;
    LP lp;
    vector<Solution> points;
    Builder(const vector<V>& c, int i,double u,double g,double floor):
     n(c.size()),b(1-g),target(floor),lp(c,c[i],u,vector<double>(n,1.)){
        auto l=lp.solve(1,0),r=lp.solve(1,1);
        points.push_back(l);
        points.push_back(r);
        fill(0,l,1,r,0);
    }
    void fill(double x,const Solution& l,double y,const Solution& r,int depth){
        if(depth>60||r.L-l.L<1.e-9)return;
        double w=(l.H-r.H)/(r.L-l.L);
        if(w<=x+1e-9||w>=y-1e-9)return;
        double bound=(l.H+l.L*w)/pow(.5*(1+pow(w,1/b)),b);
        if(bound>target-1.e-7)return;
        auto z=lp.solve(1,w);
        points.push_back(z);
        fill(x,l,w,z,depth+1);
        fill(w,z,y,r,depth+1);
    }
    void write(){
        printf("%zu\n",points.size());
        for(auto& z:points) {
            for(int k=0;k<R;k++)if(z.i[k]<2*n+12&&z.v[k]>1.e-10){
                double y=min(z.v[k],10.);
                printf("%d %lld ",z.i[k],llround(y*B*(z.i[k]>=2*n?1.-1.e-7:1.-5.e-7)));
            }
            puts("");
        }
    }
};
int main(int argc,char**argv){
 if(argc!=5)return 1;
 double lm=atof(argv[1]),g=atof(argv[2]);
 ifstream f(argv[3]);
 vector<V>c;
 V v;double a;
 while(f>>v[0]){
  for(int j=1;j<18;j++) if(!(f>>v[j]))return 1;
  if(!(f>>a)||a<=0)return 1;
  for(double&x:v)x=round(x*B/a)/B;
  c.push_back(v);
 }
 int n=c.size();
 printf("%d %lld\n",n,(I)floor(exp2(-lm)*B)-1);
 for(auto v:c){for(double x:v)printf("%lld ",llround(x*B));puts("");}
 double quota=atof(argv[4]);
 for(int i=0;i<n;i++)Builder(c,i,exp2(-lm),g,exp2(-quota)).write();
}
