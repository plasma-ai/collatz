using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
public class FiniteL {
 static int[] C=new int[40001];
 static int gcd(int a,int b){while(b>0){int t=a%b;a=b;b=t;}return a;}
 static int[] Solve(int D,int M,int side){
    int[] K=Enumerable.Range(0,D/8).Select(i=>side+i*8).Where(k=>M==4 || k%3!=0).ToArray();
    int n=K.Length;
    double[] x=Enumerable.Repeat(1.0/n,n).ToArray();
    var active=new Dictionary<int,double[]>();
    int[] order=Enumerable.Range(1,D/(2*M)).OrderBy(j=>D/gcd(j,D)).ToArray();
    var g=new double[n];
    var tab=new double[D];
    for(int h=0;h<D;h++)tab[h]=(h==0?28000000:C[80000*Math.Min(h,D-h)/D])/1e6;
    int last=0;
    for(int it=0;it<500;it++){
       bool full=last==0;
       last=0;
       foreach(int j in full?order:active.Keys.ToArray()){
          double[] b;
          if(!active.TryGetValue(j,out b)){
             b=g;for(int i=0;i<n;i++)b[i]=tab[K[i]*j%D];
          }
          double avg=0;
          for(int i=0;i<n;i++)avg+=x[i]*b[i];
          if(avg<.77745)continue;
          if(b==g){ active.Add(j,g);g=new double[n]; }
          double sq=1e-10;
          for(int i=0;i<n;i++)sq+=x[i]*(b[i]-avg)*(b[i]-avg);
          double h=Math.Min(4,1.15*(avg-.776)/sq);
          double q=0;
          for(int i=0;i<n;i++){x[i]*=Math.Exp(-h*b[i]);q+=x[i];}
          for(int i=0;i<n;i++)x[i]/=q;
          last++;
       }
       if(full && last==0){
          int[] w=new int[D/8];
          for(int i=0;i<n;i++)w[K[i]/8]=(int)Math.Round(x[i]*1e9);
          return w;
       }
    }
    throw new Exception("no law at "+D+" "+M+" "+side);
 }
 static long Test(int D,int M,int side,int[] w){
    if(w.Length!=D/8 || w.Any(a=>a<0))throw new Exception("size");
    long mass=w.Sum(i=>(long)i);
    if(mass<999900000 || mass>1000100000)throw new Exception("mass");
    if(M==12) for(int i=0;i<w.Length;i++)if((8*i+side)%3==0 && w[i]!=0)throw new Exception("support");
    long peak=0;
    for(int j=1;j<=D/(2*M);j++){
        long v=0;
        for(int i=0;i<w.Length;i++){
            int h=(8*i+side)*j%D;
            int cost=h==0?28000000:C[(int)(80000L*Math.Min(h,D-h)/D)];
            v+=(long)cost*w[i];
        }
        peak=Math.Max(peak,(v+mass-1)/mass);
    }
    if(peak*9>=7000000)throw new Exception("score");
    return peak;
 }
 public static void Run(bool generate){
    Buffer.BlockCopy(File.ReadAllBytes("capsL.bin"),0,C,0,4*C.Length);
    if(C.Any(v=>v<0 || v>15000000))throw new Exception("cost");
    int[] primes={3,5,7,11,13,17,19,23};
    int[] need={48,72,80,88,96,104,112,120,128,136,144,152,160,168,176,192,200,216,240,264,360};
    using(var file=File.Open("finiteL.bin",generate?FileMode.Create:FileMode.Open,generate?FileAccess.Write:FileAccess.Read))
    using(var log=new StreamWriter("finiteL.log")){
       int count=0;
       for(int D=8;D<=10080;D+=8){
          if(primes.Count(p=>D%p==0)<3 || !need.Any(p=>D%p==0))continue;
          foreach(int M in new[]{4,12}){
             if(M==12 && D%3!=0)continue;
             foreach(int s in new[]{1,3}){
                 int[] w=new int[D/8];
                 byte[] raw=new byte[D/2];
                 if(generate){
                    w=Solve(D,M,s);
                    Buffer.BlockCopy(w,0,raw,0,raw.Length);
                    file.Write(raw,0,raw.Length);
                 }else{
                    if(file.Read(raw,0,raw.Length)!=raw.Length)throw new Exception("truncated");
                    Buffer.BlockCopy(raw,0,w,0,raw.Length);
                 }
                 log.WriteLine("{0} {1} {2} {3}",D,M,s,Test(D,M,s,w)); count++;
             }
          }
       }
       if(file.Position!=file.Length)throw new Exception("length");
       log.WriteLine("PASS "+count);
    }
 }
}
