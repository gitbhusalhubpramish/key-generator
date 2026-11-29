import sympy
import random

mn = random.random()*10000
p = sympy.randprime(mn, mn+10000)
q = sympy.randprime(mn, mn+10000)

n = (p-1) * (q-1)

e=0
while True:
	e = random.randrange(2,n)
	if math.gcd(e,phi) == 1:
		break
d = pow(e,-1, phi)
