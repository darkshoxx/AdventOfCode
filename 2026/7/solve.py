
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
ats = {}
betweens = {}
froms = {}
locations = {}
def parse_at(line:str):
    parts = line.split(" ")
    target = parts[0]
    co_x, co_y = parts[3].split(",")
    ats[target] = (int(co_x), int(co_y))

def parse_between(line:str):
    parts = line.split(" ")
    target = parts[0]
    lim_1 = parts[3]
    lim_2 = parts[5]
    betweens[target] = (lim_1, lim_2)

def parse_from(line:str):
    parts = line.split(" ")
    target = parts[0]
    dist_x, dist_y = parts[2].split(",")
    neighbour = parts[4]
    froms[target] = [(int(dist_x), int(dist_y)), neighbour]

def parse_input():
    for line in lines:
        if "between" in line:
            parse_between(line)
        elif "from" in line:
            parse_from(line)
        elif "at" in line:
            parse_at(line)
        else:
            raise Exception

def solve():
    parse_input()
    for key, value in ats.items():
        locations[key] = value
    ic(len(betweens.keys()))
    ic(len(froms.keys()))
    changed = True
    while ("SHOVEL" not in locations.keys()) or not changed :
        # alternate between testing betweens and froms
        changed = False
        to_pop = []
        for key, value in betweens.items():
            if value[0] in locations.keys() and value[1] in locations.keys():
                changed = True
                new_x = (locations[value[0]][0] + locations[value[1]][0])/2
                new_y = (locations[value[0]][1] + locations[value[1]][1])/2
                locations[key] = (new_x, new_y)
                to_pop.append(key)
        for key in to_pop:
            betweens.pop(key)
        to_pop = []
        for key, value in froms.items():
            if value[1] in locations.keys():
                changed = True
                new_x = locations[value[1]][0] + value[0][0]
                new_y = locations[value[1]][1] + value[0][1]
                locations[key] = (new_x, new_y)
                to_pop.append(key)
        for key in to_pop:
            froms.pop(key)
    ic(locations["SHOVEL"])
    ic(len(betweens.keys()))
    ic(len(froms.keys()))
# solve()
# Part 2
sym_froms = []
def symmetrise_froms():
    for key, value in froms.items():
        (my_x, my_y), neighbour = value
        sym_froms.append((key,neighbour,(my_x, my_y)))
        sym_froms.append((neighbour,key,(-my_x, -my_y)))
sym_betweens = []
def symmetries_betweens():
    # schema: X = alpha*y + beta*z becomes X:((Y,Z),(alpha, beta))
    # original B = (A+C)/2 is B:((A,C),(1/2,1/2))
    # and becomes A = ((B,C),(2,-1))
    # and becomes C = ((A,B),(-1,2))
    # that's old, new is
    # (b,a,c,(1/2,1/2))
    for b, value in betweens.items():
        a,c = value
        sym_betweens.append((b,a,c,(1/2,1/2)))
        sym_betweens.append((a,b,c,(2,-1)))
        sym_betweens.append((c,a,b,(-1,2)))

def solve2():
    solve()
    symmetrise_froms()
    symmetries_betweens()
    changed = True
    while ("X" not in locations.keys()) and changed:
        # alternate between testing betweens and froms
        changed = False
        to_pop = []
        for item in sym_betweens:
            b, a, c, coefficients = item
            if a in locations.keys() and c in locations.keys():
                changed = True
                to_pop.append(item)
                new_x = locations[a][0]*coefficients[0] + locations[a][1]*coefficients[1]
                new_y = locations[c][0]*coefficients[0] + locations[c][1]*coefficients[1]
                locations[b] = (new_x, new_y)
        to_pop_sym = []
        for item in to_pop:
            b,a,c ,coords = item
            if coords[0] == 2:
                new_a = b
                new_b = a
                new_c = c
            elif coords[1] == 2:
                new_a = a
                new_b = c
                new_c = b
            else:
                new_a = a
                new_b = b
                new_c = c
            
            to_pop_sym.append((new_b,new_a,new_c,(1/2,1/2)))
            to_pop_sym.append((new_a,new_b,new_c,(2,-1)))
            to_pop_sym.append((new_c,new_a,new_b,(-1,2)))
 
        for item in to_pop_sym:
            try:
                sym_betweens.remove(item)
            except (KeyError, ValueError):
                pass
        to_pop = []
        for item in sym_froms:
            a,b,coords = item
            if b in locations.keys():
                changed = True
                new_x = locations[b][0] + coords[0]
                new_y = locations[b][1] + coords[1]
                locations[a] = (new_x, new_y)
                to_pop.append(item)
                to_pop.append((b,a,(-coords[0],-coords[1])))
        for key in to_pop:
            try:
                # symmetrise
                sym_froms.remove(key)
            except (KeyError, ValueError):
                pass
        ic("X" in locations.keys())
        ic(len(sym_betweens))
        ic(len(sym_froms))
        ic(len(locations.keys()))
    # still not there
    
    ic("X" in locations.keys())
    # Notes: We might have to create a logical, algebraic path where all unknowns disappear.    
    # idea: create a growing equation X = const + a*alpha + b*beta + c*gamma + c*delta+...
    # where in each iteration, if a is known, a*alpha is absorbed into the constant 
    # and if a coefficient is 0, it gets removed.
    # and if a variable appears twice, it gets absorbed: c*gamma + c*delta = c*(gamma+delta)
    # Format: [X,consttuple,{var:[coeff],var:[coeff]}]
    # Allows for recursion if necessary
    def absorb_zero(vec):
        my_dict = vec[2]
        new_dict = {}
        for key,value in my_dict.items():
            if sum(value)!= 0:
                new_dict[key]=value
        return [vec[0], vec[1], new_dict]
    def absorb_known(vec:list[str | list | dict],key,value):
        coeff = vec[2][key]
        new_x = coeff[0]*value[0]
        new_y = coeff[1]*value[1]
        tup = (new_x+vec[1][0], new_y+vec[1][1])
        new_dict = vec[2].pop(key)
        return [vec[0], tup, new_dict]
    def test_found(vec):
        if len(vec[2])==0:
            return True
        return False
    def expand_from(vec, my_tuple):
        intercept = vec[1]
        my_dict = vec[2] 
        key = my_tuple[0]
        factor = my_dict[key]
        new_intercept = (intercept[0] + my_tuple[2][0], intercept[1] + my_tuple[2][1])
        my_dict.pop(key)
        my_dict[my_tuple[1]] = factor
        return [vec[0], new_intercept, my_dict]
    def expand_between(vec, my_tuple):
        my_dict = vec[2] 
        key = my_tuple[0]
        factor = my_dict[key]
        my_dict.pop(key)
        my_dict[my_tuple[1]] = factor*my_tuple[3][0]
        my_dict[my_tuple[2]] = factor*my_tuple[3][1]
        return [vec[0],vec[1], my_dict]

    intercept = (0, 0)
    vec = ["X", intercept, {"JHH": 2, "WQG":-1}]
    def solve_backwards(vec):
        vec = absorb_zero(vec)
        vec = absorb_known(vec)
        if test_found(vec):
            return vec[1]
        # Iterate through dict= vec[2] and instructions in sym_betweens and sym_froms




solve2()
# sym_froms.append((key,neighbour,(my_x, my_y))) k = n + tup

# sym_betweens.append((b,a,c,(1/2,1/2))) b = a/2 + c/2
# JHH is between X and WQG (JHH, X, WQG, (1/2,1/2))
# (a,b,c,(2,-1)
# becomes (X, JHH, WQG, (2, -1))