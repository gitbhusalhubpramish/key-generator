import math
import random

def is_prime(n):
	if n==1:
		return False
	if n==2:
		return True
	if n%2==0:
		return False
	for i in range(3, math.sqrt(n), 2):
		if n%i==0:
			return False
	return True


def genrandom(min_val, max_val):
	while True:
		val = math.randint(min_val, max_val)
		if is_prime(val):
			return val

