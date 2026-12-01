import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with R.urlopen(r) as f:return json.load(f)
def X(i):q=i>>2;return (i&3)*2+(q&1),q
def V(x,y):return (y<<2)+((x-(y&1))>>1)
D=((1,1),(-1,1),(1,-1),(-1,-1))
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)];O=[[-1]*4 for _ in range(32)]
for i in range(32):
 x,y=X(i)
 for d in range(4):
  a,b=D[d];nx,ny=x+a,y+b
  if 0<=nx<8 and 0<=ny<8:S[i][d]=V(nx,ny)
  nx,ny=x+2*a,y+2*b
  if 0<=nx<8 and 0<=ny<8:J[i][d]=V(nx,ny);O[i][d]=V(x+a,y+b)
def F(m):return (0,1) if m=="b" else (2,3)
def G(m,i):return i>>2==(7 if m=="b" else 0)
def C(b,i,m,k,p,o):
 n=0
 for d in (0,1,2,3) if k else F(m):
  a,t=O[i][d],J[i][d]
  if a>=0 and t>=0 and b[a]!="." and b[a].lower()!=m and b[t]==".":
   n+=1;q=b[a];b[a]="."
   if not k and G(m,t):o.append(p+[t])
   elif C(b,t,m,k,p+[t],o)==0:o.append(p+[t])
   b[a]=q
 return n
def L(b,m):
 o=[]
 for i,c in enumerate(b):
  if c!="." and c.lower()==m:C(b,i,m,c.isupper(),[i],o)
 if o:return o
 for i,c in enumerate(b):
  if c!="." and c.lower()==m:
   for d in (0,1,2,3) if c.isupper() else F(m):
    t=S[i][d]
    if t>=0 and b[t]==".":o.append([i,t])
 return o
def M(p):
 s=""
 for i in p:x,y=X(i);s+=chr(97+x)+str(y+1)
 return s
def A(b,p):
 n=b[:];q=n[p[0]];n[p[0]]="."
 for k in range(len(p)-1):
  f,t=p[k],p[k+1]
  if abs((f>>2)-(t>>2))==2:
   x1,y1=X(f);x2,y2=X(t);n[V((x1+x2)//2,(y1+y2)//2)]="."
 n[p[-1]]=q.upper() if q.isupper() or(q=="b" and p[-1]>>2==7)or(q=="w" and p[-1]>>2==0)else q
 return n
PC=[0]*32
for i in range(32):
 x,y=X(i)
 if 2<=x<=5:PC[i]=3*min(x,7-x)+2*min(y,7-y)
def E(b,m):
 s=0;c=0
 for i,q in enumerate(b):
  if q==".":continue
  c+=1
  if q.islower():v=100+(5*(i>>2) if q=="b" else 5*(7-(i>>2)))+(8 if (i>>2)in(0,7) else 0)
  else:v=135+PC[i]
  s+=v if q.lower()==m else -v
 return s+s*(24-c)//60
def W(m):return "w" if m=="b" else "b"
LIM=20000
K=[0,0];T={}
class Z(Exception):pass
def N(b,m,d,a,e):
 K[0]+=1
 if K[0]>LIM:raise Z
 y="".join(b)+m;t=T.get(y)
 if t and t[0]>=d and(t[2]==0 or(t[2]==1 and t[1]>=e)or(t[2]==2 and t[1]<=a)):return t[1]
 s=L(b,m)
 if not s:return -9000-d
 ext=d<1 and len(s[0])>2 and K[1]<4000
 if d<1 and not ext:return E(b,m)
 if ext:K[1]+=1
 q=t[3] if t and t[3] in s else None
 if q:s.remove(q);s.insert(0,q)
 elif len(s)>1:s.sort(key=lambda p:-(len(p)if len(p)>2 else 0))
 v=-99999;g=2
 for p in s:
  u=-N(A(b,p),W(m),d-1 if d>0 else 0,-e,-a)
  if u>v:
   v=u;q=p
   if v>a:
    a=v;g=0
    if a>=e:break
 T[y]=(d,v,g,q)
 return v
def Q(p,ms):
 b=list(p[0]);m=p[1]
 ps=[[V(ord(t[i])-97,int(t[i+1])-1) for i in range(0,len(t),2)]for t in ms]
 best=ps[0];K[0]=0;K[1]=0
 for d in range(1,40):
  try:
   sc=-99999;bm=best
   for q in ps:
    u=-N(A(b,q),W(m),d-1,-99999,99999)
    if u>sc:sc=u;bm=q
   best=bm
  except Z:break
 return M(best)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":Q(g["position"].split(),g["legal_moves"])})
