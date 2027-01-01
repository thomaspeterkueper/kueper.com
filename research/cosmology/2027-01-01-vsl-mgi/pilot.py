"""MGI-LC-01: synthetic geometry diagnostic, v0.1.0, 2027-01-01.
No observational data, no network, Python 3 standard library.
"""
import math, json, time
Z=(0.2,0.5,1.0,1.5,2.0)
def E(z,w0=-1.,wa=0.,om=.3):
    return math.sqrt(om*(1+z)**3+(1-om)*(1+z)**(3*(1+w0+wa))*math.exp(-3*wa*z/(1+z)))
def C(z,eps): return 1+eps*z/(1+z)
def distance(z,eps,w0=-1.,wa=0.,n=400):
    h=z/n
    f=lambda x:C(x,eps)/E(x,w0,wa)
    return h*(f(0)+f(z)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,n)))/3
def obs(eps,w0,wa,n=400):
    return [distance(z,eps,w0,wa,n) for z in Z]+[E(z,w0,wa) for z in Z]
def score(a,b): return sum(((x-y)/(.01*y))**2 for x,y in zip(a,b))
def main():
    start=time.monotonic()
    assert C(0,.3)==1 and C(1,0)==1
    assert abs(distance(1,0,n=200)-distance(1,0,n=400))<1e-8
    for z in Z:
        assert abs(C(z,-.1)/E(z)-1/(E(z)/C(z,-.1)))<1e-14
    grid=[(i/20,-1+j/20,k/10) for i in range(-4,5) for j in range(-4,5) for k in range(-4,5)]
    values=[(p,obs(*p)) for p in grid]
    results=[]
    for label,truth in [('null',(0.,-1.,0.)),('propagation',(-.1,-1.,0.)),('expansion',(0.,-.9,-.2))]:
        target=obs(*truth)
        for family,allowed in [('LCDM',lambda p:p==(0.,-1.,0.)),('VSL',lambda p:p[1:]==(-1.,0.)),('CPL',lambda p:p[0]==0.),('joint',lambda p:True)]:
            chi,p=min((score(v,target),p) for p,v in values if allowed(p))
            results.append(dict(case=label,family=family,chi2=round(chi,6),eps=p[0],w0=p[1],wa=p[2]))
        assert min(score(v,target) for p,v in values)<1e-12
    print(json.dumps(dict(version='0.1.0',grid=len(grid),redshift=Z,assumed_relative_sigma=.01,noise='none',results=results,checks='passed',elapsed_s=round(time.monotonic()-start,3)),indent=2))
if __name__=='__main__':main()
