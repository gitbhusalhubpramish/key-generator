import sympy
import random
import math
from Crypto.Util.number import long_to_bytes

mn = random.random()*10000
p = sympy.randprime(mn, mn+10000)
q = sympy.randprime(mn, mn+10000)

n = (p) * (q)
phi = (p-1)*(q-1)

e=0
while True:
	e = random.randrange(2,phi)
	if math.gcd(e,phi) == 1:
		break
d = pow(e,-1, phi)

text = input("enter text")

def encrypt(text):
	enc = []
	for ch in text:
		m = ord(ch)
		c = pow(m, e,n)
		enc.append(c)
	return enc

def decrypt(text):
	dec = ""
	for c in text:
		m = pow(c,d,n)
		dec += chr(m)
	return dec
print(long_to_bytes(n))
#print(long_to_bytes(phi))
print("".join(map(lambda x:str(long_to_bytes(x)),encrypt(text))))
print(decrypt(encrypt(text)))
