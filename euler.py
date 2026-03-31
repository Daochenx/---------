from math import * 
def Euler_method(a,b,N,eta,f):
    y = eta
    t = a
    h = (b-a)/N
    for i in range(1,N+1):
        print(y,t)
        y = y + h*f(t,y)
        t = a + i*h
    return y, t
f = lambda t,y: 2*y/t + t**2*exp(t)
a = 1
b = 1.5
N = 5
eta = 0
y,t = Euler_method(a,b,N,eta,f)
print(y,t)