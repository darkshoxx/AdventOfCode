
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
# Idea: reconstruct the square with no degrees of freedom:
# untangle input into list of pairs sorted (lowernumber,highernumber)
# create TOTAL dictionary: {light: {set of up to 4 connected edges}}
# Create status copy of total
# LEVEL 1
# Create subdictionaries of corners and edges
# Identify corner 1 as the corner with the smallest index, cache
# This shall represent the NorthWestern corner
# Identify edge 1 as the lower of the two neighbours of corner 1, cache
# This shall represent the edge to the East of corner 1, so were conceptually 
# always going clockwise.
# Identify edge 2 as the uniqe edge connected to edge 1, cache
# Walk corner to corner entire round trip: must be only edges and corners
# Remove all corners and edges from status copy
# WHILE status copy has more than 1 center piece:
    # LEVEL N
    # reclassify corners and edges of level N
    # Identify corner 1 as the corner connected to Edge 1 in Level N-1, cache
    # Identify Edge 1 as the edge connected to Edge 2 in Level N-1, cache
    # Idenfity Edge 2 as the uniqe edge connected to Edge 1 in level N, cache
    # Walk corner to corner along edges, clockwise by definition.
    # remove all corners and edges from status copy
    # LOOP
# One index remains, it is the center

total_dict:dict[int, list] = {}
cached = {}
def update_total_dict_one(ind1,ind2):
    if ind1 in total_dict.keys():
        total_dict[ind1].append(ind2)
    else:
        total_dict[ind1] = [ind2]
def update_total_dict_two(ind1,ind2):
    int1 = int(ind1)
    int2 = int(ind2)
    update_total_dict_one(int1,int2)
    update_total_dict_one(int2,int1)

def parse_line(line):
    if "," in line:
        parts = line.split(",")
        source, target = parts[0].split("-")
        update_total_dict_two(source, target)
        for item in parts[1:]:
            update_total_dict_two(source, item)
    else:
        source, target = line.split("-")
        update_total_dict_two(source, target)

for line in lines:
    parse_line(line)

ic(total_dict)

# for part 1 it's maybe quicker to just remove all edges and corners and then recompute them
def get_edges_and_corners(my_dict):
    edges=[]
    corners=[]
    for key,value in my_dict.items():
        if len(value)==2:
            corners.append((key,value))
        if len(value)==3:
            edges.append((key,value))
    return edges, corners

def solve():
    while len(total_dict)>1:
        edges, corners = get_edges_and_corners(total_dict)
        for edge_data in edges:
            for edge_conn in edge_data[1]:
                total_dict[edge_conn].remove(edge_data[0])
            total_dict.pop(edge_data[0])
        for corner_data in corners:
            for corner_conn in corner_data[1]:
                total_dict[corner_conn].remove(corner_data[0])
            total_dict.pop(corner_data[0])
        ic(total_dict)

# solve()

# Part 2
ind_nums = len(total_dict)
side_length = int(math.sqrt(len(total_dict))) #  41
ic(side_length)
grid = [[None for _ in range(side_length)] for _ in range(side_length)]
ic(grid)

def solve2():
    unique_lamps = {
        1: None,
        2: None,
        3: None,
        7: None,
        2026: None,
    }
    cache = {
        "corner_1": None,
        "edge_1": None,
        "edge_2": None,
        "corner_next_1": None,
        "edge_next_1": None,
        }
    level = 1

    while len(total_dict)>1:
        edges, corners = get_edges_and_corners(total_dict)
        actual_corners = [item[0] for item in corners]
        actual_edges = [item[0] for item in edges]
        if level==1:
            cache["corner_1"] = min(actual_corners)
            c_1_neighbours = total_dict[cache["corner_1"]]
            cache["edge_1"] = min(c_1_neighbours)
        else:
            cache["corner_1"] = cache["corner_next_1"]
            cache["edge_1"] = cache["edge_next_1"]
        if len(actual_edges)>4:
            cache["edge_2"] = [neighbour for neighbour in total_dict[cache["edge_1"]] if neighbour in actual_edges][0]
            cache["corner_next_1"] = [neighbour for neighbour in total_dict[cache["edge_1"]] if neighbour not in actual_edges + actual_corners][0]
            cache["edge_next_1"] = [neighbour for neighbour in total_dict[cache["edge_2"]] if neighbour not in actual_edges + actual_corners][0]
        sequence = []
        # walk the line counterclockwise
        sequence.append(cache["corner_1"])
        my_next = cache["edge_1"]
        while my_next != cache["corner_1"]:
            sequence.append(my_next)
            
            my_neighbours = [neighbour for neighbour in total_dict[my_next] if neighbour in actual_edges + actual_corners]
            if len(my_neighbours) != 2:
                raise Exception
            my_neighbours.remove(sequence[-2])
            my_next = my_neighbours[0]
        # find grid coordinates clockwise
        northwest = level - 1
        southeast = side_length - level 
        edge_length = side_length -2*northwest
        if len(sequence) != 4*edge_length-4:
            raise Exception
        # edge and corners in four steps
        positions = []
        # north, west to east
        for index in range(edge_length-1):
            offset = index
            positions.append((northwest+ offset,northwest))
        # east, north to south
        for index in range(edge_length-1):
            offset = index
            positions.append((southeast,northwest + offset))
        # south, east to west
        for index in range(edge_length-1):
            offset = index
            positions.append((southeast - offset,southeast))
        # west, south to north
        for index in range(edge_length-1):
            offset = index
            positions.append((northwest,southeast-offset))
        # populate grid:
        ic(positions)
        ic(sequence)
        for position_coords, lamp_index in zip(positions, sequence):
            if lamp_index in unique_lamps.keys():
                unique_lamps[lamp_index] = position_coords
            grid[position_coords[1]][position_coords[0]] = lamp_index
        # remove ring
        for corner_data in corners:
            for corner_conn in corner_data[1]:
                total_dict[corner_conn].remove(corner_data[0])
            total_dict.pop(corner_data[0])
        for edge_data in edges:
            for edge_conn in edge_data[1]:
                total_dict[edge_conn].remove(edge_data[0])
            total_dict.pop(edge_data[0])
        ic(total_dict)
        ic(grid)
        level += 1
    # catch the straggler
    centerpiece = total_dict.popitem()[0]
    grid[level-1][level-1] = centerpiece
    ic(unique_lamps)
    ic(side_length)
    for line in grid:
        print(line)
    # Rest is linear algebra (if you don't suck like me and need 3 attempts):    
    # Find rotation+reflection matrix R and translation vector t such that:
    # R*v1 + t = (47,30) = s1
    # R*v2 + t = (29,59) = s2
    # R*v3 + t = (56,35) = s3
    # R11*4 + R12*9 + t1 = 47
    # R21*4 + R22*9 + t2 = 30

    # R11*33 + R12*38 + t1 = 29
    # R21*33 + R22*38 + t2 = 59
    
    # R11*13 + R12*4 + t1 = 56
    # R21*13 + R22*4 + t2 = 35
    # determine 6x6 matrix M such that M*vars = b
    # b = (47, 30, 29, 59, 56, 35)
    # vars = R11, R12, R21, R22, t1, t2
    # M = 
    # 4  9  0  0  1 0
    # 0  0  4  9  0 1 
    # 33 38 0  0  1 0
    # 0  0  33 38 0 1
    # 13 4  0  0  1 0
    # 0  0  13 4  0 1 
    # solve M -> N = M^-1
    # N*b = var
    # populate R and t with var
    # calculate R*v2026 +t
    # in R: 
    # M = matrix(nrow=6,ncol=6,byrow=T,data=c(4,9,0,0,1,0,0,0,4,9,0,1,33,38,0,0,1,0,0,0,33,38,0,1,13,4,0,0,1,0,0,0,13,4,0,1))
    # N = solve(M)
    # b = c(47, 30, 29, 59, 56, 35)
    # var = N%*%b
    # R = matrix(nrow=2,ncol=2,byrow=T,data=var[1:4])
    # t_vec = var[5:6]
    # transform = function(vector){R%*%vector + t_vec}
    # this gives us
    # > transform(c(4,9))
    #     [,1]
    # [1,]   47
    # [2,]   30
    # > transform(c(33,38))
    #     [,1]
    # [1,]   29
    # [2,]   59
    # > transform(c(13,4))
    #     [,1]
    # [1,]   56
    # [2,]   35
    # > transform(c(27,28))
    #         [,1]
    # [1,] 36.89163
    # [2,] 51.85714
    # which is unfortunate. Repeat with examples:
    # Find rotation+reflection matrix R and translation vector t such that:
    # R*v1 + t = (11,20) = s1
    # R*v2 + t = (10,22) = s2
    # R*v3 + t = (12,20) = s3

    # R11*1 + R12*2 + t1 = 11
    # R21*1 + R22*2 + t2 = 20

    # R11*0 + R12*0 + t1 = 10
    # R21*0 + R22*0 + t2 = 22
    
    # R11*2 + R12*2 + t1 = 12
    # R21*2 + R22*2 + t2 = 20
    # determine 6x6 matrix M such that M*vars = b
    # b = (11, 20, 10, 22, 12, 20)
    # vars = R11, R12, R21, R22, t1, t2
    # M = 
    # 1  2  0  0  1 0
    # 0  0  1  2  0 1 
    # 0  0  0  0  1 0
    # 0  0  0  0  0 1
    # 2  2  0  0  1 0
    # 0  0  2  2  0 1 
    # in R: M = matrix(nrow=6,ncol=6,byrow=T,data=c(1,2,0,0,1,0,0,0,1,2,0,1,0,0,0,0,1,0,0,0,0,0,0,1,2,2,0,0,1,0,0,0,2,2,0,1))
    # N = solve(M)
    # b = c(11, 20, 10, 22, 12, 20)
    # var = N%*%b
    # R = matrix(nrow=2,ncol=2,byrow=T,data=var[1:4])
    # t_vec = var[5:6]

    # Third time's the charm
    # Find rotation+reflection matrix R and translation vector t such that:
    # R*v1 + t = (47,30) = s1
    # R*v2 + t = (29,59) = s2
    # R*v3 + t = (56,35) = s3
    # R11*4 + R12*13 + t1 = 47
    # R21*4 + R22*13 + t2 = 30

    # R11*33 + R12*31 + t1 = 29
    # R21*33 + R22*31 + t2 = 59
    
    # R11*9 + R12*4 + t1 = 56
    # R21*9 + R22*4 + t2 = 35
    # determine 6x6 matrix M such that M*vars = b
    # b = (47, 30, 29, 59, 56, 35)
    # vars = R11, R12, R21, R22, t1, t2
    # M = 
    # 4  13 0  0  1 0
    # 0  0  4  13 0 1 
    # 33 31 0  0  1 0
    # 0  0  33 31 0 1
    # 9  4  0  0  1 0
    # 0  0  9  4  0 1 
    # solve M -> N = M^-1
    # N*b = var
    # populate R and t with var
    # calculate R*v2026 +t
    # in R: 
    # M = matrix(nrow=6,ncol=6,byrow=T,data=c(4,13,0,0,1,0,0,0,4,13,0,1,33,31,0,0,1,0,0,0,33,31,0,1,9,4,0,0,1,0,0,0,9,4,0,1))
    # N = solve(M)
    # b = c(47, 30, 29, 59, 56, 35)
    # var = N%*%b
    # R = matrix(nrow=2,ncol=2,byrow=T,data=var[1:4])
    # t_vec = var[5:6]
    # transform = function(vector){R%*%vector + t_vec}
    # HELL YEAH
    #     > transform(c(27,15))
    #      [,1]
    # [1,]   45
    # [2,]   53
    # > 
solve2()
