import json,os,urllib.request as u
E=os.getenv("MAKEFUN_ENV_URL") or exit()
P=lambda a,b={}:json.load(u.urlopen(u.Request(E+a,json.dumps(b).encode(),{"content-type":"application/json"})))
M=10**5
C=(15<<28,15)
S=[-1]*128;A=[0]*32;Y=[0]*32
for q in range(32):
 r=q//4;f=q%4*2+r%2;A[q]=(0,0,2,4,7,11,16,0)[r]+3*(1<r<6)*(1<f<6)-(f%7==0)+(0,8,4,8)[f//2]*(r==0);Y[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d in range(4):
  a=1-2*(d>1);b=d%2*2-1;x=r+a;y=f+b;S[q*4+d]=x*4+y//2 if 0<=x<8 and 0<=y<8 else-1
U=[S[S[i]*4+i%4] if S[i]>=0 else-1 for i in range(128)]
def V(B,W,k,s):
 v=m=0;x=B|W
 while x:
  b=x&-x;q=b.bit_length()-1;x^=b;g=1 if B&b else-1;w=q if g>0 else 31-q
  v+=g*((130+Y[w]) if k&b else 100+A[w]);m+=g*(130 if k&b else 100)
 if m:v+=m*(24-(B|W).bit_count())//96
 return v if s==0 else -v
def j(q,g,o,t,T,f,O,d,c):
 a=0
 for w in(range(4) if g else d):
  l=U[q*4+w]
  if l<0 or o>>l&1:continue
  e=S[q*4+w]
  if not t>>e&1:continue
  a=1;v=T|(1<<e)
  if not g and c>>l&1:O.append((f,l,v,1))
  else:j(l,g,o&~(1<<e)&~(1<<q)|(1<<l),t&~(1<<e),v,f,O,d,c)
 if not a and T:O.append((f,q,T,0))
def H(B,W,k,s):
 u,t=(B,W) if s==0 else(W,B);o=B|W;c=C[s];d=(0,1) if s==0 else(2,3);O=[];T=[]
 x=u
 while x:
  b=x&-x;q=b.bit_length()-1;x^=b;g=k&b>0
  j(q,g,o&~b,t,0,q,O,d,c)
  if not O:
   for w in(range(4) if g else d):
    y=S[q*4+w]
    if y>=0 and not o>>y&1:T.append((q,y,0,not g and c>>y&1))
 return O or T
def Q(B,W,k,s,m):
 f,t,c,w=m
 if s==0:B^=1<<f;B|=1<<t;W&=~c
 else:W^=1<<f;W|=1<<t;B&=~c
 k&=~c
 if k>>f&1:k^=1<<f;k|=1<<t
 elif w:k|=1<<t
 return B,W,k,1-s
def Z(t):
 p=t.split();s=p[0];B=W=k=0
 for i,ch in enumerate(s):
  c=ch.lower()
  if c=='b':B|=1<<i
  elif c=='w':W|=1<<i
  if ch.isupper():k|=1<<i
 return B,W,k,0 if p[1]=='b' else 1,int(p[2])
class F:
 def __init__(s):s.t={};s.h=[0]*2048;s.k={};s.n=0;s.a=0
 def o(s,m,t,p):
  l=s.k.get(p);h=s.h
  def w(v):
   f,r,c,e=v
   return 1000000 if v[:3]==t else(5000+c.bit_count()*1000 if c else 0)+500*e+(800 if l==(f,r) else 0)+h[f*32+r]
  return sorted(m,key=w,reverse=1)
 def x(s,B,W,K,y,d,a,b,p,q,g):
  s.n+=1
  if s.n>=12000 and p:s.a=1;return 0
  if q>=40:return 0
  m=H(B,W,K,y)
  if not m:return -M+p
  if g>=400:return 0
  c=m[0][2]
  if d<=0 and not c:return V(B,W,K,y)+8*(len(m)-7)
  e=B|W<<32|K<<64|y<<96|q<<97
  t=None;v=s.t.get(e)
  if v and v[0]>=d:
   z,f2,bm=v[1:]
   z=z-p if z>M-1000 else z+p if z<-M+1000 else z
   if f2==0 or f2==1 and z>=b or f2==2 and z<=a:return z
   t=bm
  m=s.o(m,t,p);a0=a;be=-M-1;bv=m[0]
  for i,vv in enumerate(m):
   B2,W2,K2,y2=Q(B,W,K,y,vv)
   q2=0 if vv[2] else q+1
   if i==0:z=-s.x(B2,W2,K2,y2,d-1,-b,-a,p+1,q2,g+1)
   else:
    z=-s.x(B2,W2,K2,y2,d-1,-a-1,-a,p+1,q2,g+1)
    if not s.a and a<z<b:z=-s.x(B2,W2,K2,y2,d-1,-b,-a,p+1,q2,g+1)
   if s.a:return 0
   if z>be:be,bv=z,vv
   if z>a:a=z
   if a>=b:
    if not vv[2] and not vv[3]:s.k[p]=(vv[0],vv[1]);s.h[vv[0]*32+vv[1]]+=d**2+1
    break
  if len(s.t)<3e5:
   z2=be+p if be>M-1000 else be-p if be<-M+1000 else be
   s.t[e]=(d,z2,2 if be<=a0 else 1 if be>=b else 0,bv[:3])
  return be
 def r(s,B,W,K,y,q,g):
  m=H(B,W,K,y)
  if not m:return None
  if len(m)==1:return m[0]
  s.n=0;s.a=0;o=m[:];be=o[0]
  for d in range(1,15):
   z=[];a=-M-1;ab=0
   for i,v in enumerate(o):
    B2,W2,K2,y2=Q(B,W,K,y,v);e=0 if v[2] else q+1;F=lambda:-s.x(B2,W2,K2,y2,d-1,-M-1,-a,1,e,g+1)
    zc=F() if i<1 else -s.x(B2,W2,K2,y2,d-1,-a-1,-a,1,e,g+1)
    if i>0 and not s.a and zc>a:zc=F()
    if s.a:ab=1;break
    z.append((zc,v))
    if zc>a:a=zc
   if ab:break
   z.sort(key=lambda x:-x[0]);o=[v for _,v in z];be=o[0]
   if z[0][0]>=M-1000:break
  return be
def T(m,l):
 for s in l:
  q=[(int(s[i+1])-1)*4+(ord(s[i])-97)//2 for i in range(0,len(s),2)]
  if q[0]!=m[0] or q[-1]!=m[1]:continue
  c=0
  for a,b in zip(q,q[1:]):
   if abs(a//4-b//4)==2:c|=1<<(a+b)//2+a//4%2
  if c==m[2]:return s
 return l[0]
R=F()
while 1:
 g=P("/game")
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,y,q=Z(g["position"])
  m=R.r(B,W,K,y,q,g["plies"])
  l=g["legal_moves"];t=T(m,l) if m else l[0]
  g=P("/move",{"game":g["game"],"move":t})
