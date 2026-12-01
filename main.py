import os,json,urllib.request as u
H=os.environ["MAKEFUN_ENV_URL"]
def P(p,d):
 for _ in range(3):
  try:
   q=u.Request(H+p,json.dumps(d).encode(),{"Content-Type":"application/json"});return json.loads(u.urlopen(q,timeout=9).read())
  except Exception:pass
 raise SystemExit(1)
D=[]
for i in range(32):
 r=i//4+1;f=i%4*2+(r+1)%2;D.append(chr(97+f)+str(r))
R=[int(x[1])for x in D];F=[ord(x[0])-97 for x in D]
def X(f,r):return(r-1)*4+f//2 if 0<=f<8 and 1<=r<9 and(f+r)%2 else -1
S=[[]for _ in range(32)];J=[[]for _ in range(32)]
for i in range(32):
 for a,b in((1,1),(-1,1),(1,-1),(-1,-1)):
  t=X(F[i]+a,R[i]+b)
  if t>=0:S[i].append(t)
  o=X(F[i]+a,R[i]+b);l=X(F[i]+2*a,R[i]+2*b)
  if o>=0 and l>=0:J[i].append((o,l))
S=[tuple(x)for x in S];J=[tuple(x)for x in J]
MB=[100+(R[i]-1)*5+(6 if R[i]==1 else 0)for i in range(32)]
KB=[176-abs(F[i]-3)-abs(R[i]-4)for i in range(32)]
V=[0]*128
V[98]=100;V[66]=170;V[119]=100;V[87]=170
N=[0];K=8000;Y={}
class Z(Exception):pass
def jc(b,i,p,c,a,f,s):
 o=[]
 for x,y in J[i]:
  if b[y]!=46 or b[x]==46 or(b[x]&16>0)==(s<0):continue
  if p&32 and R[y]-R[i]!=2*f:continue
  n=bytearray(b);n[x]=46;n[i]=46;n[y]=p;n=bytes(n)
  if p&32 and R[y]==(8 if f>0 else 1):o.append((a[0],a[1:]+(y,),c+(x,)))
  else:
   z=jc(n,y,p,c+(x,),a+(y,),f,s);o+=z if z else[(a[0],a[1:]+(y,),c+(x,))]
 return o
def G(b,s):
 f=1 if s>0 else -1;C=[];M=[]
 for i,p in enumerate(b):
  if p==46 or(p&16>0)==(s>0):continue
  z=jc(b,i,p,(),(i,),f,s)
  if z:C+=z
  for t in S[i]:
   if b[t]==46 and(not p&32 or R[t]-R[i]==f):M.append((i,(t,),()))
 return C or M
def A(b,m,s):
 n=bytearray(b);p=n[m[0]];n[m[0]]=46
 for x in m[2]:n[x]=46
 y=m[1][-1]
 if p&32 and R[y]==(8 if s>0 else 1):p-=32
 n[y]=p;return bytes(n)
def ct(b,s):
 f=1 if s>0 else -1;n=0
 for i,p in enumerate(b):
  if p==46 or(p&16>0)==(s>0):continue
  for t in S[i]:
   if b[t]==46 and(not p&32 or R[t]-R[i]==f):n+=1
  for x,y in J[i]:
   if b[y]==46 and b[x]!=46 and(b[x]&16>0)!=(s<0) and(not p&32 or R[y]-R[i]==2*f):n+=1
 return n
def ev(b,s,m,o):
 t=0
 for i,p in enumerate(b):
  if p==98:t+=MB[i]
  elif p==119:t-=MB[31-i]
  elif p==66:t+=KB[i]
  elif p==87:t-=KB[31-i]
 return s*t+2*(m-o)
def ok(b,s,y):
 v=sum(V[b[c]]for c in y[2])
 return -v-(60 if R[y[1][-1]]==(8 if s>0 else 1) else 0)
def qs(b,s,a,be,l):
 N[0]+=1
 if N[0]>K:raise Z
 m=G(b,s)
 if not m:return -9999+l
 e=ev(b,s,len(m),ct(b,-s))
 if e>=be:return be
 if e>a:a=e
 for y in sorted([x for x in m if x[2]],key=lambda y:-sum(V[b[c]]for c in y[2])):
  v=-qs(A(b,y,s),-s,-be,-a,l+1)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,l):
 N[0]+=1
 if N[0]>K:raise Z
 if d<=0:return qs(b,s,a,be,l)
 m=G(b,s)
 if not m:return -9999+l
 m.sort(key=lambda y:ok(b,s,y))
 t=Y.get((b,s))
 if t and t in m:m.remove(t);m.insert(0,t)
 w=-99999;g=m[0]
 for y in m:
  v=-sr(A(b,y,s),-s,d-1,-be,-a,l+1)
  if v>w:w=v;g=y
  if v>=be:Y[(b,s)]=y;return be
  if v>a:a=v
 Y[(b,s)]=g;return w
def rt(b,s,d,p):
 m=G(b,s);m.sort(key=lambda y:ok(b,s,y))
 lo=-99999;hi=99999
 if p is not None:lo=p-40;hi=p+40
 for _ in range(2):
  a=lo;v=-99999;w=m[0]
  for y in m:
   x=-sr(A(b,y,s),-s,d-1,-hi,-a,1)
   if x>v:v=x;w=y
   if x>a:a=x
  if p is None or lo<v<hi:return w,v
  lo=-99999;hi=99999
 return w,v
def ch(b,s):
 Y.clear();m=G(b,s)
 if len(m)==1:return m[0]
 p=None;w=m[0]
 for d in range(1,13):
  N[0]=0
  try:w,p=rt(b,s,d,p)
  except Z:break
  if abs(p)>9000:break
 return w
def ms(m):return"".join(D[x]for x in(m[0],)+m[1])
while 1:
 g=P("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  q=g["position"];b=q[:32].encode();s=1 if q[33]=="b" else -1
  m=G(b,s);L=g.get("legal_moves")or[]
  z=[ms(x)for x in m]
  if set(z)!=set(L)or not z:mv=L[0]if L else None
  else:
   try:mv=ms(ch(b,s))
   except Exception:mv=z[0]
  if mv is None:break
  g=P("/move",{"game":g["game"],"move":mv})
