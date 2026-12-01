import json,os,urllib.request as u
V=os.getenv("MAKEFUN_ENV_URL")
R=[1,1,-1,-1];A=[-1,1,-1,1]
S=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);w=[]
 for d in range(4):
  a=r+R[d];b=f+A[d]
  w.append(a*4+(b>>1)if 0<=a<8 and 0<=b<8 else-1)
 S.append(w)
PM=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
PK=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
CB=0xF0000000;CW=15;CM=[CB,CW]
B=W=K=D=Q=G=N=0;NL=32000
T={};L=[[0,0]for _ in range(32)];H=[0]*1024;Z=[]
class X(Exception):pass
def Y():
 global N
 N+=1
 if N>NL:raise X
 return G>=400 or Q>=40
def E(k):return(0,3)if k else((0,1)if D==0 else(2,3))
def j(a,c,k,o,e,n,v):
 d,z=E(k);f=0
 for x in range(d,z+1):
  q=S[c][x]
  if q<0:continue
  l=S[q][x]
  if l<0 or o>>l&1:continue
  if 0==e>>q&1:continue
  f=1;w=n|1<<q
  if not k and(CM[D]>>l&1):p=a|l<<5|1<<10|w<<11
  else:j(a,l,k,o&~(1<<q),e&~(1<<q),w,v);continue
  if p not in v:v.append(p)
 if n and not f:
  p=a|c<<5|n<<11
  if p not in v:v.append(p)
def g(q=0):
 U,n=(W,B)if D else(B,W)
 O=B|W;v=[];p=U
 while p:
  l=p&-p;s=l.bit_length()-1;p-=l
  j(s,s,K>>s&1,O&~l,n,0,v)
 if q or v:return v
 p=U
 while p:
  l=p&-p;s=l.bit_length()-1;p-=l
  k=K>>s&1;d,z=E(k)
  for x in range(d,z+1):
   t=S[s][x]
   if t>=0 and not O>>t&1:v.append(s|t<<5|(1<<10 if not k and(CM[D]>>t&1)else 0))
 return v
def M(m):
 global B,W,K,D,Q,G
 Z.append((B,W,K,D,Q,G));a=m&31;b=m>>5&31;d=m>>10&1;e=m>>11
 if D==0:W&=~e;B^=1<<a|1<<b
 else:B&=~e;W^=1<<a|1<<b
 h=K>>a&1;K&=~e
 if h:K^=1<<a|1<<b
 elif d:K|=1<<b
 Q=0 if e else Q+1;G+=1;D^=1
def z():
 global B,W,K,D,Q,G
 B,W,K,D,Q,G=Z.pop()
def e():
 m=p=n=0
 for u,v in((B,1),(W,-1)):
  b=u
  while b:
   l=b&-b;s=l.bit_length()-1;b-=l;n+=1
   t=s if v>0 else 31-s
   if K>>s&1:m+=v*175;p+=v*PK[t]
   else:m+=v*100;p+=v*PM[t]
 s=m+p+m*(24-n)//64
 return s if D==0 else-s
def C(n):
 s=0
 while n:
  l=n&-n;q=l.bit_length()-1;n-=l
  s+=175 if K>>q&1 else 100
 return s
def o(m,y,p):
 if y==m:return 999999
 a=m&31;b=m>>5&31;n=m>>11;s=0
 if n:s=C(n)+10000
 if m>>10&1:s+=500
 if m in L[p]:s+=9000
 return H[a*32+b]+s
def r(d,a,b,p):
 if Y():return 0
 if 0>=d:return q(a,b,p)
 k=B|W<<32|K<<64|D<<96|Q<<97;y=T.get(k)
 if y and y[0]>=d:
  s=y[2]
  if y[1]==1:return s
  if y[1]==2 and b<=s:return s
  if y[1]==3 and a>=s:return s
 v=g()
 if not v:return p-100000
 w=y[3] if y else 0;v.sort(key=lambda m:o(m,w,p),reverse=1)
 u=-10**9;a0=a
 for m in v:
  M(m);s=-r(d-1,-b,-a,p+1);z()
  if u<s:u=s;w=m
  if a<u:a=u
  if b<=a:
   if m>>11==0:
    L[p][0],L[p][1]=m,L[p][0]
    H[(m&31)*32+(m>>5&31)]+=d*d
   T[k]=d,2,u,w
   return u
 T[k]=d,1 if u>a0 else 3,u,w
 return u
def q(a,b,p):
 if Y():return 0
 s=e()
 if b<=s:return b
 if a<s:a=s
 v=g(1)
 if not v:
  if g():return s
  return p-100000
 v.sort(key=lambda m:C(m>>11),reverse=1)
 for m in v:
  M(m);s=-q(-b,-a,p+1);z()
  if a<s:a=s
  if b<=a:break
 return a
def P(s):
 global B,W,K,D,Q
 B=W=K=0
 for j,c in enumerate(s[:32]):
  if c in'bB':B|=1<<j
  elif c in'wW':W|=1<<j
  if c.isupper():K|=1<<j
 D=s[33]=='w';Q=int(s[35:])
def F(s):
 p=[(ord(s[i+1])-49)*4+(ord(s[i])-97)//2 for i in range(0,len(s),2)];n=0
 for u,v in zip(p,p[1:]):
  if abs((v>>2)-(u>>2))<2:continue
  f=(u&3)*2+(u>>2&1);h=(v&3)*2+(v>>2&1)
  n|=1<<(((u+v)>>3)*4+((f+h)//2>>1))
 return p[0]|p[-1]<<5|n<<11
def c(s,v,p):
 global G,N
 P(s);G=p
 if len(v)==1:return v[0]
 w=[]
 for x in v:
  n=F(x);a=n&31;b=n>>5&31
  if not K>>a&1 and(CM[D]>>b&1):n|=1<<10
  w.append((n,x))
 w.sort(key=lambda x:o(x[0],0,1),reverse=1)
 b=w[0][1];y=[0]*len(w);N=0
 for d in range(1,15):
  try:
   l=-100001
   for i,(n,x) in enumerate(w):
    M(n);s=-r(d-1,-100001,-l,1);z();y[i]=s
    if l<s:l=s
   b=w[y.index(max(y))][1]
   w=[x for _,x in sorted(zip(y,w),key=lambda z:-z[0])]
   y=[0]*len(w)
  except X:break
 return b
def O(p,b):
 return json.load(u.urlopen(V+p,json.dumps(b).encode()))
while 1:
 a=O("/game",{})
 if a["status"]=="done":break
 while a["status"]=="your_move":a=O("/move",{"game":a["game"],"move":c(a["position"],a["legal_moves"],a["plies"])})
