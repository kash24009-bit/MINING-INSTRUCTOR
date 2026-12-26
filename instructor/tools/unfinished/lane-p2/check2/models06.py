"""Step 4 for Ch 6: the model questions worked numerically."""
from fractions import Fraction as F
import math
D=lambda f,x,h=1e-6:(f(x+h)-f(x-h))/(2*h); near=lambda a,b,e=1e-5:abs(a-b)<e*max(1,abs(b)); ok=[]
def t(n,c): ok.append((n,bool(c)))
V=lambda t_:4/3*math.pi*((2*t_+1)/3)**3; t('6.1',all(near(D(V,x),8*math.pi/27*(2*x+1)**2) for x in (0,1,2.5)))
t('6.2 2/5',near(2*math.pi*(1/(math.pi*5)),2/5)); x,y=12,math.sqrt(169-144); t('6.3 ladder -24/5',near(-x/y*2,-4.8))
t('6.4 a=2',near(D(lambda x:(2*x**3+1)/3,1),2)); t('6.5 5/(48pi)',near(15/D(lambda h:math.pi*(3*h)**2*h/3,4),5/(48*math.pi))); t('6.6 r=h/3',F(5,15)==F(1,3))
f=lambda x:16*math.sin(x)/(4+math.cos(x))-x; t('6.8',all(near(D(f,x),math.cos(x)*(56-math.cos(x))/(4+math.cos(x))**2) and D(f,x)<0 for x in (1.6,2,2.5,3.1)))
f=lambda x:2*x**3-3*x; t('6.9',all((D(f,x)>0)==(abs(x)>1/math.sqrt(2)) for x in (-3,-.8,-.6,0,.6,.8,3)))
f=lambda x:math.pi/2-math.atan(math.sin(x)+math.cos(x)); t('6.10',all((D(f,x)>0)==(x>math.pi/4) for x in (.1,.5,.78,.79,1.5,2.5,3.1)))
f=lambda x:x*x*math.exp(-x); t('6.11',all((D(f,x)>0)==(x<2) for x in (.1,1,1.99,2.01,5)))
b=-1; g=lambda x:b/x; print('6.12 b=-1: f(-1)=',g(-1),' f(1)=',g(1),' strictly increasing on R-{0} as one set:',g(-1)<g(1),'; on (-inf,0) and on (0,inf) apart:',g(-2)<g(-1) and g(1)<g(2))
h=lambda a,b:(lambda x:(a*x-b)/((x-1)*(x-4))); t('6.13 a=1 b=5',near(h(1,5)(3),1) and abs(D(h(1,5),3))<1e-6)
f=lambda x:math.log(x)/x; t('6.14 e',abs(D(f,math.e))<1e-8 and f(math.e)>f(2.5) and f(math.e)>f(3)); m=lambda x:-3*x*x+6*x+9; t('6.15 12',m(1)==12 and max(m(k/1000) for k in range(-5000,5000))==12)
s=math.sqrt(3); A=lambda x:x*(12-3*x)/2+s/4*x*x; X=12/(6-s); t('6.17',abs(D(A,X))<1e-6 and near((12-3*X)/2,(18-6*s)/(6-s)) and (12-3*X)/2>0)
S=lambda x:x**3+(5-x)**3; t('6.18 25/2',abs(D(S,2.5))<1e-6 and S(2.5)<S(2.4) and 2*2.5**2==12.5); f=lambda x:math.sin(x)*(1+math.cos(x)); vals=[f(k*math.pi/10000) for k in range(10001)]; t('6.19',near(max(vals)+min(vals),3*s/4))
print(len(ok),'checks',sum(c for _,c in ok),'true; false:',[n for n,c in ok if not c])
