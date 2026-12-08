
from icecream import ic
import math
from pathlib import Path
HERE = Path(__file__).parent
INPUT = HERE / "input_small.txt"

with open(INPUT, "r") as file_obj:
    full = file_obj.read()
    file_obj.seek(0)
    lines = file_obj.readlines()

lines = [line.strip("\n") for line in lines]
fullsinglestring = full = "".join(lines)

seed = lines[0].split(": ")[1]
start = int(lines[1].split(": ")[1])
length = int(lines[2].split(": ")[1])

ic(seed)
ic(start)
ic(length)

# Part 1: Find the number of iterations
# 122333444455555.... nnnnnnnnnnnnnnnnnnn......
#                        ^                  ^   
#                        k                  k+l
# k=start starts at the n-th iteration, and goes for start+length steps, so the 
# last iteration is the smallest triangular number smaller than k+l
# in the small input, k+l = 68 and the last step is 11.
# The inverse Triangle function is defined as T'(n) = (sqrt(8n+1)-1)/2
# and indeed 11 < T'(68) < 12
def maxit(n):
    return math.floor((math.sqrt(8*n+1)-1)/2)
def triangle(n):
    return ((2*n+1)**2-1)/8
ic(maxit(start + length))
# for actual input, that's 57
def solve(start):
    vector = list(seed)
    for i in range( maxit(start+length)+1):
        copies = vector[i:(2*i+1)]
        for j in reversed(copies):
            vector.append(j)
    target = "".join(vector[start-1:(start+length-1)])
    ic("".join(vector))
    ic(target)
solve(start)
# Part 2
start_2 = start + 100000000000000
ic(maxit(start_2+length))
# solve(maxit(start_2))
# input_small: 14142135
# input: 14142135
# solve(start_2) yeah DUH that doesn't work
# You'd have to solve this backwards. Start with the interval you want to reach:
# 122333444455555.... nnnnnnnnnnnnnnnnnnn......
#                        ^                  ^   
#                        k                  k+l
# In iteration 1, determine which iterations the letters from k to k+l come from
# Given how big n is (14142135) and relatively small the lenght l (8 or 16),
# this can at most come from the iterations n and n+1, so two in total.
# So we need to know all numbers that were generated in steps n and n+1.
# These will be on the interval from T'(n) and T'(n+1) I think?
# Check the example: in step 10 the last "d" is written, in step 11 the first 
# "ceacbed" is written. 
# Data: Step 10, first written: 51, last written: 60, written from: [10;19]
# Data: Step 11, first written: 62, last written: 71, written from: [11;20]
# that means the entirety of the symbols between 20 and 51 is irrellevant!
# Let's check if T'(n) and T'(n+1) are between the same two integers:
ic(maxit(start_2+length))
ic(maxit(start_2))
# and just in case, the indices of the targets
ic(maxit(start_2+length-1))
ic(maxit(start_2-1))
# yeah all the same.
# So all the information is written in Step 14142135
ic(triangle(14142135))
ic(triangle(14142135)+14142135)
# That checks out. General pattern should be:
# Data: Step n, first written: l(seed) + T(n) - n , last written: l(seed) + T(n) + n-1, written from:[n;n+n-1]
# importantly: written from:[n;n+n-1] 
# Data: Step 14142135, first written 8 + 100000012392315 - 14142135, 
# last written: 8 + 100000012392315, from [14142135, 28284269]
# We also want to carry through the interval of interest in those preimages. 
# The interval of interest, i.e. the password in iteration 1, is 
# from 100000000000000 + 1683 to 100000000000000 + 1683 + 16
# if we abbreviate 100000000000000 as big, then we have
# lim_1 = big + start, lim^1 = big + start + length.
# It is an interval of lenght lim^1 - lim_1 = length = 16, which can be pulled
# backwards as a shift! But the reversal must be respected. This is particularly
# tricky when both limit points have different inverse triagulars such 
# as in the example: 10 < T'(60) < 11 < T'(67) < 12
# But in the regular input, both lim_1 and lim^1 are written in 
# Step 14142135. We take the letters from 14142135 to 2*14142135 and 
# write them backwards from 99999998250180 to 100000012392315
# in particular, 2*14142135-1 goes to 99999998250180,
# and 14142135 goes to 100000012392315

# The writing map is defined as:
# write(index) = m*index + b
# with m = Dy/Dx = (y2-y1)/(x2-x1) = (99999998250180 - 100000012392315)/(14142135) = -1
# b = 2*14142135 + 99999998250180 =  100000026534450
# so write(index) = 100000026534450 - index
# which means it's inverse is just
# write_from(index) = 100000026534450 - index
# chucking our limits in there we see:
# write_from(lim_1) = 100000026534450 - lim_1 = 100000026534450 - big - start
# = 26534450 - start
# write_from(lim^1) = 100000026534450 - lim^1 = 100000026534450 - big - start - len
# = 26534450 - start - len
# In iteration 2, we determine where the interval [14142135, 28284269] is written from.
# OR we cheat, because solve(maxit(start_2)) is feasible in a couple of seconds.
# So we generate the full string from 1 to 14142135:


vector = list(seed)
for i in range( maxit(maxit(start_2)+length)+1):
    copies = vector[i:(2*i+1)]
    for j in reversed(copies):
        vector.append(j)
ic("".join(vector[26534450 - start:26534450 - start - length]))