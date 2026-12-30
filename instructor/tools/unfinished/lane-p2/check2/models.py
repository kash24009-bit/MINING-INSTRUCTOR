"""Step 4: the Pack's model questions worked by machine (answers typed from my own working, compared with the printed keys)."""
from fractions import Fraction as F
import math, itertools
def mul(A,B): return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
def det(M):
    if len(M)==1: return M[0][0]
    return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)))
def minor(M,i,j): return [r[:j]+r[j+1:] for k,r in enumerate(M) if k!=i]
def adj(M):
    n=len(M); return [[(-1)**(i+j)*det(minor(M,j,i)) for j in range(n)] for i in range(n)]
def inv(M): d=F(det(M)); return [[x/d for x in r] for r in adj(M)]
def T(M): return [list(r) for r in zip(*M)]
def add(A,B,s=1): return [[a+s*b for a,b in zip(x,y)] for x,y in zip(A,B)]
def sc(k,A): return [[k*a for a in r] for r in A]
I=lambda n:[[int(i==j) for j in range(n)] for i in range(n)]
ok=[]
def t(name,c): ok.append((name,bool(c)))
# ---- Ch 3
A=[[F(abs(i-3*j),2) for j in (1,2)] for i in (1,2)]; t('3.1 B',T(A)==[[1,F(1,2)],[F(5,2),2]])
t('3.3 x=2',[x for x in range(-50,51) if 3*x==x*x+2 and -6==x*x-5*x]==[2])
t('3.4 64',sum(1 for m in itertools.product((1,-1),repeat=9) if all(m[3*i+j]==m[3*j+i] for i in range(3) for j in range(3)))==64)
t('3.5',[x for x in range(-50,51) if x*x-3*x==-2]==[1,2] and [y for y in range(-50,51) if y*y-9*y==-20]==[4,5])
t('3.6 order 1x3',mul([[4],[1],[3]],[[-1,2,1]])==[[-4,8,4],[-1,2,1],[-3,6,3]])
f=lambda a:[[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]
t('3.7',all(abs(x-y)<1e-12 for r,s in zip(mul(f(.7),f(-.3)),f(.4)) for x,y in zip(r,s)))
p,q,r=2,3,F(1-4,3); t('3.8 B',mul([[-p,q],[r,p]],[[-p,q],[r,p]])==I(2) and 1-p*p-q*r==0)
t('3.9 C',mul([[1,1],[1,-1]],[[3,2],[1,-1]])==[[4,1],[2,3]])
A=[[3,2,0],[1,4,0],[0,0,5]]; t('3.11',mul(A,A)==[[11,14,0],[7,18,0],[0,0,25]] and add(add(mul(A,A),sc(7,A),-1),sc(10,I(3)))==[[0]*3]*3)
A=[[0,1],[-1,0]]; t('3.12 +-5',mul(add(sc(3,I(2)),sc(4,A)),add(sc(3,I(2)),sc(4,A),-1))==sc(25,I(2)))
A=[[1,0],[0,0]]; D=add(I(2),A,-1); t('3.13 -1',mul(A,A)==A and mul(D,mul(D,D))==add(sc(-1,A),I(2)))
t('3.14',mul([[160,70],[100,40]],[[30000],[20000]])==[[6200000],[3800000]])
t('3.16 pi/3',abs(2*math.cos(math.pi/3)-1)<1e-12); t('3.17 2',3*-1+0+5==2)
A=[[2,4],[5,6]]; t('3.19',add(A,T(A))==[[4,9],[9,12]] and add(A,T(A),-1)==[[0,-1],[1,0]] and add([[2,F(9,2)],[F(9,2),6]],[[0,-F(1,2)],[F(1,2),0]])==A)
A2=[[3,-4,4],[0,-1,0],[-2,2,-3]]; t('3.20',mul(A2,A2)==I(3))
B=[[2,1],[7,5]]; Ai=sc(F(1,4),B); A=inv(Ai); t('3.21 D',inv(sc(4,A))==sc(F(1,16),B))
# ---- Ch 4
for x,y,z in ((2,3,5),(-1,4,7)): t('4.1',det([[1+x,1,1],[1,1+y,1],[1,1,1+z]])==x*y+y*z+z*x+x*y*z)
t('4.2 pi/4',abs(2*math.sin(math.pi/4)*math.cos(math.pi/4)-1)<1e-12); t('4.3 224',8*4*7==224)
t('4.4 0',det([[0,2,-3],[-2,0,5],[3,-5,0]])==0); t('4.5 16',F(det([[3,1,1],[9,3,1],[5,7,1]]),2)==16)
t('4.6',all(det([[x,y,1],[3,1,1],[9,3,1]])==-2*x+6*y for x,y in ((1,0),(0,1),(4,9)))); t('4.7 5',-det(minor([[1,2,3],[2,3,1],[3,1,2]],2,1))==5)
g=lambda x:det([[3,-1,math.sin(3*x)],[-7,4,math.cos(2*x)],[-11,7,2]])
t('4.9 0, pi/6',abs(g(0))<1e-9 and abs(g(math.pi/6))<1e-9); s=[g(k*math.pi/2/20000) for k in range(20001)]
t('4.9 no other root',sum(1 for a,b in zip(s[1:],s[2:]) if a*b<0 or b==0)==1)
A=[[1,1,-1],[2,3,1],[-3,1,7]]; t('4.11',det(A)==-8 and adj(A)==[[20,-8,4],[-17,4,-3],[11,-4,1]])
A=[[1,2,-2],[-1,3,0],[0,-2,1]]; Bi=[[3,-1,1],[-15,6,-5],[5,-2,2]]; t('4.12',det(A)==1 and adj(A)==[[3,2,6],[1,1,2],[2,2,5]] and mul(Bi,inv(A))==[[10,7,21],[-49,-34,-103],[17,12,36]])
t('4.13 -1',det([[1,3,3],[1,3,4],[1,4,3]])==-1)
A=mul([[17,10],[0,-16]],inv([[4,0],[-1,-2]])); t('4.14',A==[[3,-5],[2,8]] and inv(A)==sc(F(1,34),[[8,5],[-2,3]]))
A=[[2,-3,5],[3,2,-4],[1,1,-2]]; t('4.16',det(A)==-1 and adj(A)==[[0,-1,2],[2,-9,23],[1,-5,13]] and mul(inv(A),[[11],[-5],[-3]])==[[1],[2],[3]])
A=[[4,3,2],[2,4,6],[6,2,3]]; t('4.18',det(A)==50 and adj(A)==[[0,-5,10],[30,0,-20],[-20,10,10]] and mul(inv(A),[[60],[90],[70]])==[[5],[8],[8]])
P=[[1,-1,0],[2,3,4],[0,1,2]]; Q=[[2,2,-4],[-4,2,-4],[2,-1,5]]; t('4.19',mul(Q,P)==sc(6,I(3)) and mul(Q,[[3],[17],[7]])==[[12],[-6],[24]])
A=[[3,2,1],[4,-1,2],[7,3,-3]]; t('4.20',det(A)==62 and adj(A)==[[-3,9,5],[26,-16,-2],[19,5,-11]] and mul(inv(T(A)),[[14],[4],[0]])==[[1],[1],[1]])
# ---- Ch 13
PR=list(itertools.permutations('MFS')); Fm=[p for p in PR if p[1]=='F']; t('13.3 1',len([p for p in Fm if 'S' in (p[0],p[2])])==len(Fm)==2)
t('13.4 A',F(len({3,5}),3)==F(2,3)); PA,PB=F(1,5),F(3,5); PAB=F(2,3)*PB; t('13.5 formula gives 2/5',PA+PB-PAB==F(2,5)); print('13.5: P(A)=',PA,' P(A and B)=',PAB,' possible:',PAB<=min(PA,PB))
t('13.6 2/9',F(2,9)*2+F(2,9)==F(2,3)); t('13.7',F(100-55,100)==F(45,100)); U=F(3,8)+F(1,2)-F(1,4); t('13.8',U==F(5,8) and (1-U)/(1-F(1,2))==F(3,4))
t('13.9 5/21',F(11,22)*F(10,21)==F(5,21)); S=list(itertools.product(range(1,7),repeat=2)); a={s for s in S if sum(s)==10}; b={s for s in S if s[0]!=4}
t('13.10',(len(a),len(b),len(a&b))==(3,30,2) and F(3,36)*F(30,36)==F(5,72)!=F(2,36)); t('13.12 15/16',1-F(1,4)**2==F(15,16))
P=[F(1,2),F(1,3),F(2,3),F(1,5)]; tot=0
for w in itertools.product((0,1),repeat=4):
    if sum(w)<=1:
        k=F(1)
        for x,p in zip(w,P): k*=p if x else 1-p
        tot+=k
t('13.13 19/45',tot==F(19,45)); t('13.14',all(x*(1-y)==F(1,4) and (1-x)*y==F(1,6) for x,y in ((F(1,3),F(1,4)),(F(3,4),F(2,3)))))
t('13.15 6/11',F(1,6)/(1-F(25,36))==F(6,11)); t('13.17 11/21',F(2,6)*F(3,7)+F(4,6)*F(8,14)==F(11,21))
c=math.comb; t('13.18 41/63',F(c(3,2),21)==F(1,7) and F(c(4,2),21)==F(2,7) and F(12,21)==F(4,7) and F(1,7)*F(7,9)+F(2,7)*F(5,9)+F(4,7)*F(6,9)==F(41,63))
t('13.19 1/2',F(8,10)*F(2,10)/(F(2,10)*F(8,10)+F(8,10)*F(2,10))==F(1,2)); t('13.20 9/11',F(3,5)/(F(3,5)+F(2,5)*F(1,3))==F(9,11))
print(len(ok),'checks,',sum(c for _,c in ok),'true; false:',[n for n,c in ok if not c])
