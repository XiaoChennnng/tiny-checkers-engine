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
MID=[0]*1024
for i in range(32):
 x,y=X(i)
 for d in range(4):
  if J[i][d]>=0:MID[i*32+J[i][d]]=O[i][d]
W={'.':0,'b':1,'B':2,'w':3,'W':4}
def F(m):return (0,1) if m==0 else (2,3)
def G(m,i):return i>>2==(7 if m==0 else 0)
def C(b,i,m,k,p,o):
 n=0
 for d in (0,1,2,3) if k else F(m):
  a,t=O[i][d],J[i][d]
  if a>=0 and t>=0 and b[a] and (b[a]-1)>>1!=m and not b[t]:
   n+=1;q=b[a];b[a]=0
   if not k and G(m,t):o.append(p+[t])
   elif C(b,t,m,k,p+[t],o)==0:o.append(p+[t])
   b[a]=q
 return n
def L(b,m):
 o=[]
 for i,c in enumerate(b):
  if c and (c-1)>>1==m:C(b,i,m,c&1==0,[i],o)
 if o:return o
 for i,c in enumerate(b):
  if c and (c-1)>>1==m:
   for d in (0,1,2,3) if c&1==0 else F(m):
    t=S[i][d]
    if t>=0 and not b[t]:o.append([i,t])
 return o
def M(p):
 s=""
 for i in p:x,y=X(i);s+=chr(97+x)+str(y+1)
 return s
def A(b,p):
 n=b[:];q=n[p[0]];n[p[0]]=0
 for k in range(len(p)-1):
  f,t=p[k],p[k+1]
  if abs((f>>2)-(t>>2))==2:n[MID[f*32+t]]=0
 n[p[-1]]=q+1 if q&1 and((q==1 and p[-1]>>2==7)or(q==3 and p[-1]>>2==0))else q
 return n
PC=[0]*32;MT=[0]*32
for i in range(32):
 x,y=X(i)
 if 2<=x<=5:PC[i]=3*min(x,7-x)+2*min(y,7-y)
 MT[i]=3*y+(10 if y==0 else 0)+(3 if 2<=x<=5 else 0)+(-5 if x in(0,7) else 0)
def E(b,m):
 s=0;c=0
 for i,q in enumerate(b):
  if not q:continue
  c+=1
  d=(q-1)>>1
  if q&1==0:v=175+PC[i]
  else:v=100+MT[i if d==0 else ((7-(i>>2))<<2)+(i&3)]
  s+=v if d==m else -v
 return s+s*(24-c)//60
LIM=9000;GB=500000
K=[0,0,0];T={};KI=[[-1,-1] for _ in range(40)];H=[0]*1024
class Z(Exception):pass
def N(b,m,d,a,e,n=1):
 K[0]+=1;K[2]+=1
 if K[0]>(LIM if K[2]<GB else 1500):raise Z
 y=bytes(b)+bytes((m,));t=T.get(y)
 if t and t[0]>=d and(t[2]==0 or(t[2]==1 and t[1]>=e)or(t[2]==2 and t[1]<=a)):return t[1]
 s=L(b,m)
 if not s:return -9000-d
 ext=d<1 and (len(s[0])>2 or abs(s[0][0]-s[0][1])in(7,9)) and K[1]<6000
 if d<1 and not ext:return E(b,m)
 if ext:K[1]+=1
 if len(s)>1:s.sort(key=lambda p:-(len(p)if len(p)>2 else 0))
 q=t[3] if t else None
 if q in s:s.remove(q);s.insert(0,q)
 for k in KI[d]:
  if k in s and s[0]!=k:s.remove(k);s.insert(1,k);break
 v=-99999;g=2
 for p in s:
  u=-N(A(b,p),1-m,d-1 if d>0 else 0,-e,-a)
  if u>v:
   v=u;q=p
   if v>a:
    a=v;g=0
    if n and len(p)<3 and KI[d][0]!=p:KI[d]=[p,KI[d][0]]
    if a>=e:break
 T[y]=(d,v,g,q)
 return v
def Q(p,ms):
 if len(T)>250000:T.clear()
 b=[W[c] for c in p[0]]
 m=0 if p[1]=="b" else 1
 ps=[[V(ord(t[i])-97,int(t[i+1])-1) for i in range(0,len(t),2)]for t in ms]
 best=ps[0];K[0]=0;K[1]=0
 for d in range(1,40):
  try:
   sc=-99999;bm=best
   for q in ps:
    u=-N(A(b,q),1-m,d-1,-99999,99999)
    if u>sc:sc=u;bm=q
   best=bm
  except Z:break
 return M(best)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 T.clear();K[2]=0
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":Q(g["position"].split(),g["legal_moves"])})
