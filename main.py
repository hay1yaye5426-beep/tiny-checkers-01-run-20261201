import json,os,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL") or os._exit(1)
def p(a,b):
 r=u.Request(U+a,data=json.dumps(b).encode())
 try:
  with u.urlopen(r)as x:return json.load(x)
 except Exception:os._exit(1)
S=[-1]*128;T=[-1]*128;A=(0,0,2,4,7,11,16,0);P=[0]*32;Q=[0]*32
for q in range(32):
 r,f=q//4,(q%4)*2+(q//4)%2
 P[q]=100+A[r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+((8,4)[f==4] if r==0 and f in(2,4,6) else 0)
 Q[q]=130+3*(min(f,7-f)+min(r,7-r))-6
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+y//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:T[q*4+d]=x*4+y//2
def e(B,W,K,s):
 v=m=0;x=B
 while x:
  b=x&-x;x^=b;q=b.bit_length()-1
  if K&b:v+=Q[q];m+=130
  else:v+=P[q];m+=100
 y=W
 while y:
  b=y&-y;y^=b;q=31-(b.bit_length()-1)
  if K&b:v-=Q[q];m-=130
  else:v-=P[q];m-=100
 v+=m*(24-(B|W).bit_count())//96
 return v if s==0 else-v
def j(q,k,o,t,a,f,z,d,c):
 y=0
 for w in((0,1,2,3) if k else d):
  l=T[q*4+w]
  if l<0 or o>>l&1:continue
  h=S[q*4+w]
  if not t>>h&1:continue
  y=1;u=a|1<<h
  if not k and c>>l&1:z.append((f,l,u,1))
  else:j(l,k,o&~(1<<h)&~(1<<q)|1<<l,t&~(1<<h),u,f,z,d,c)
 if not y and a:z.append((f,q,a,0))
def g(B,W,K,s):
 u,t=(B,W)if s==0 else(W,B);o=B|W;c=15<<28*(1-s);d=((0,1),(2,3))[s];z=[];v=[];x=u
 while x:
  b=x&-x;q=b.bit_length()-1;x^=b;k=K&b;j(q,k,o&~b,t,0,q,z,d,c)
  if not z:
   for w in((0,1,2,3) if k else d):
    y=S[q*4+w]
    if y>=0 and not o>>y&1:v.append((q,y,0,not k and c>>y&1))
 return z or v
def m(B,W,K,s,v):
 f,t,a,w=v
 if s==0:B,W=(B^1<<f)|1<<t,W&~a
 else:W,B=(W^1<<f)|1<<t,B&~a
 K&=~a
 if K>>f&1:K=(K^1<<f)|1<<t
 elif w:K|=1<<t
 return B,W,K,1-s
class C:
 def __init__(s):s.t={};s.h=[0]*1024;s.k={};s.n=0;s.a=0
 def o(s,v,u,y):
  k=s.k.get(y);h=s.h
  def f(z):
   a,b,c,d=z
   if u and z[:3]==u:return 1000000
   r=5000+c.bit_count()*1000 if c else 0
   if d:r+=500
   if k==z[:2]:r+=800
   return r+h[a*32+b]
  return sorted(v,key=f,reverse=True)
 def x(s,B,W,K,w,d,a,b,y,q,z):
  s.n+=1
  if s.n>=18000:s.a=1;return 0
  if q>=40:return 0
  v=g(B,W,K,w)
  if not v:return -100000+y
  if z>=400:return 0
  c=v[0][2]!=0
  if d<=0 and not c:return e(B,W,K,w)+8*(len(v)-7)
  k=B|W<<32|K<<64|w<<96|q<<97;u=None;t=s.t.get(k)
  if t and t[0]>=d:
   r,f,h=t[1:];r=r-y if r>99000 else r+y if r<-99000 else r
   if f==0:return r
   if f==1 and r>=b:return r
   if f==2 and r<=a:return r
   u=h
  v=s.o(v,u,y);a0=a;bs=-100001;bm=v[0]
  for i,mv in enumerate(v):
   B2,W2,K2,w2=m(B,W,K,w,mv);q2=0 if mv[2] else q+1
   if i==0:r=-s.x(B2,W2,K2,w2,d-1,-b,-a,y+1,q2,z+1)
   else:
    r=-s.x(B2,W2,K2,w2,d-1,-a-1,-a,y+1,q2,z+1)
    if not s.a and a<r<b:r=-s.x(B2,W2,K2,w2,d-1,-b,-a,y+1,q2,z+1)
   if s.a:return 0
   if r>bs:bs,bm=r,mv
   if r>a:a=r
   if a>=b:
    if not mv[2] and not mv[3]:s.k[y]=(mv[0],mv[1]);s.h[mv[0]*32+mv[1]]+=d*d+1
    break
  if len(s.t)<3e5:
   r=bs+y if bs>99000 else bs-y if bs<-99000 else bs
   s.t[k]=(d,r,2 if bs<=a0 else 1 if bs>=b else 0,bm[:3])
  return bs
 def r(s,B,W,K,w,q,z):
  v=g(B,W,K,w)
  if not v:return None
  if len(v)==1:return v[0]
  s.n=0;s.a=0;o=v[:];bs=o[0]
  for d in range(1,15):
   t=[];a=-100001;f=0
   for mv in o:
    B2,W2,K2,w2=m(B,W,K,w,mv)
    r=-s.x(B2,W2,K2,w2,d-1,-100001,-a,1,0 if mv[2] else q+1,z+1)
    if s.a:f=1;break
    t.append((r,mv))
    if r>a:a=r
   if f:break
   t.sort(key=lambda x:-x[0]);o=[x[1]for x in t];bs=o[0]
   if t[0][0]>=99000:break
  return bs
def t(mv,l):
 for s in l:
  q=[]
  for i in range(0,len(s),2):q.append((int(s[i+1])-1)*4+(ord(s[i])-97)//2)
  if q[0]!=mv[0] or q[-1]!=mv[1]:continue
  c=0
  for a,b in zip(q,q[1:]):
   if abs(a//4-b//4)==2:c|=1<<S[a*4+(2 if b//4<a//4 else 0)+(1 if b%4>a%4 else 0)]
  if c==mv[2]:return s
 return l[0]
E=C()
while(G:=p("/game",{}))["status"]!="done":
 while G["status"]=="your_move":
  a,s,q=G["position"].split();B=W=K=0
  for i,ch in enumerate(a):
   if ch in"bB":B|=1<<i
   if ch in"wW":W|=1<<i
   if ch in"BW":K|=1<<i
  mv=E.r(B,W,K,s!="b",int(q),G["plies"])
  L=G["legal_moves"]
  G=p("/move",{"game":G["game"],"move":t(mv,L) if mv else L[0]})
