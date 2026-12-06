from icecream import ic
import math
from pathlib import Path
HERE = Path(__file__).parent
INPUT = HERE / "input.txt"

with open(INPUT, "r") as file_obj:
    full = file_obj.read()
    file_obj.seek(0)
    lines = file_obj.readlines()

lines = [line.strip("\n") for line in lines]
fullsinglestring = full = "".join(lines)

# Part 1
# Idea: Cache after 1st instruction and cache after 2nd instruction

digits = {0,1,2,3,4,5,6,7,8,9}

def concat(base, value):
    return 10*base+value

def mult(base, value):
    return base*value

def div(base, value): # what if base=0?
    return math.floor(base/value)

def replace(base, value1, value2):
    return int("".join([letter if letter != str(value1) else str(value2) for letter in str(base)]))

def _oct(base):
    return int(oct(base)[2:])

def backsp(base):
    return math.floor(base/10)

def it_concat(number:int)-> set[int]:
    return {concat(number, digit) for digit in digits}

def it_mult(number:int)-> set[int]:
    return {mult(number, digit) for digit in digits}

def it_div(number:int)-> set[int]:
    return {div(number, digit) for digit in digits if digit!=0}

def it_replace(number:int)->set[int]:
    return {replace(number, digit1, digit2) for digit1 in digits for digit2 in digits}# could eliminate diagonal for 10% efficiency

def it_oct(number:int)-> set[int]:
    return set({_oct(number)})

def it_backsp(number:int)-> set[int]:
    return set({backsp(number)})

it_funcs_all = {
    it_concat,
    it_mult,
    it_div,
    it_replace,
    it_oct,
    it_backsp
}
from functools import partial

f1 = partial(replace,value1=0, value2=7)
f2 = partial(div,value=2)
f3 = partial(concat,value=1)
f4 = partial(mult,value=8)
f5 = partial(replace,value1=1, value2=9)
f6 = _oct
f7 = partial(mult,value=7)
f8 = backsp
f9 = partial(concat,value=3)

set_funcs = {
    f1,
    f2,
    f3,
    f4,
    f5,
    f6,
    f7,
    f8,
    f9,
}


init = {0}
level_1 = set()
for func in set_funcs:
    level_1 = level_1.union({func(0)})
ic(level_1)

level_2 = set()
for item in level_1:
    for func in set_funcs:
        level_2 = level_2.union({func(item)})
ic(level_2)
ic(len(level_2))

level_3 = set()
for item in level_2:
    for func in set_funcs:
        level_3 = level_3.union({func(item)})
ic(level_3)
ic(len(level_3))
ic(sum(level_3))


# Part 2
# set_changed = True
# numbers_set = {0}
# lagged_length = len(numbers_set)
# while set_changed:
#     for item in numbers_set:
#         for func in set_funcs:
#             new_val = func(item)
#             if new_val < 10000:
#                 numbers_set = numbers_set.union({new_val})
#     ic(len(numbers_set))
    
#     if len(numbers_set) == lagged_length:
#         set_changed = False
#     else:
#         lagged_length = len(numbers_set) 
# ic(numbers_set)
# ic(sum(numbers_set))
# ic(len(numbers_set))


# But that's slow!
ic("FASTER")
set_changed = True
numbers_set = {0}
numbers_set = {0}
new_numbers = numbers_set
while set_changed:
    lagged_length = len(numbers_set)
    lagged_new_numbers = numbers_set
    numbers_set = set()
    for item in lagged_new_numbers:
        for func in set_funcs:
            new_val = func(item)
            if new_val < 10000:
                new_numbers = new_numbers.union({new_val})
    ic(len(new_numbers))
    # ic(new_numbers)
    numbers_set = numbers_set.union(new_numbers)
    
    if len(numbers_set) == lagged_length:
        set_changed = False
ic(numbers_set)
ic(sum(numbers_set))
ic(len(numbers_set))