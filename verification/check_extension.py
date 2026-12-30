"""Direct channel check of two readout choices and the cadence scaling."""
import numpy as np
from scipy.linalg import expm, expm_frechet

N = np.array([[1., 1.], [0., -1.]])
X = np.array([[0., 1.], [1., 0.]])
I = np.eye(2)
P = np.diag([1., 0.])


def dissipator(a):
    b = a.T @ a
    return np.kron(a,a)-(np.kron(b,I)+np.kron(I,b))/2


B, S = dissipator(N), dissipator(X)
for h in (0.01, 0.003, 0.001):
    v = expm(-h*N.T@N/2)[:, 0]
    q = I-np.outer(v,v)/(v@v)
    out = (expm(h*B)@P.ravel()).reshape(2,2)
    moving = np.trace(q@out)/h**3
    fixed = out[1,1]/h**2
    assert abs(moving-1/3)<3*h and abs(fixed-1/4)<3*h
    for kap in [h, h**2, h**3]:
        f, df = expm_frechet(h*(B+kap*S), h*S)
        p, dp = [np.trace(q@(z@P.ravel()).reshape(2,2)) for z in (f, df)]
        rate = 4*kap*dp**2/(h*p*(1-p))
        predicted = 4*kap/(kap+h**2/3)
        assert abs(rate/predicted-1)<8*h
    print("h, tracked cubic and fixed quadratic coefficients:",h,moving,fixed)
