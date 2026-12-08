import math


def concat(base, value):
    return 10*base+value

def mult(base, value):
    return base*value

def div(base, value):
    return math.floor(base/value)

def replace(base, value1, value2):
    return int("".join([letter if letter != str(value1) else str(value2) for letter in str(base)]))

def _oct(base):
    return int(oct(base)[2:])

def backsp(base):
    return math.floor(base/10)

print(concat(22,5))
print(mult(22,5))
print(div(22,5))
print(replace(25,5,6))
print(_oct(9))
print(backsp(2553))
print(backsp(0))