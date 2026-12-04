from math import floor

from icecream import ic
from pathlib import Path
HERE = Path(__file__).parent
INPUT = HERE / "input.txt"

with open(INPUT, "r") as file_obj:
    full = file_obj.read()
    file_obj.seek(0)
    lines = file_obj.readlines()

lines = [line.strip("\n") for line in lines]
# Part 1
# Just count all squares?
x_max = len(lines[0])-1
y_max = len(lines)-1
square_count = 0
for x_pos in range(0, x_max):
    for y_pos in range(0, y_max):
        if lines[y_pos][x_pos] == "#":
            max_dist = min(y_max-y_pos+1, x_max-x_pos+1)
            for dist in range(1, max_dist):
                if (lines[y_pos+dist][x_pos] == "#") and (lines[y_pos][x_pos + dist] == "#") and (lines[y_pos+dist][x_pos + dist] == "#"):
                    square_count +=1
ic(square_count)

def pos_test(data, ind_y, ind_x):
    if (ind_y >=0 ) and (ind_y < len(data)):
        if (ind_x >=0 ) and (ind_x < len(data[0])):
            return data[ind_y][ind_x]
    return "."

# Part 2
# Just iterate through both restrictions?
square_count = 0
for x_pos in range(0, x_max):
    for y_pos in range(0, y_max):
        if lines[y_pos][x_pos] == "#":
            max_east = x_max-x_pos+1
            max_south_help = y_max - y_pos + 1
            lim_s = max_south_help
            # delta_s = max_south_help-max_east
            # max_south = min(lim_s, delta_s)
            max_south = lim_s

            for step_x in range(1, max_east):
                for step_y in range(0, max_south+1):
                    if (pos_test(lines,y_pos+step_y,x_pos+step_x) == "#") and (pos_test(lines,y_pos + step_x + step_y,x_pos + step_x - step_y) == "#") and (pos_test(lines,y_pos+step_x,x_pos -step_y) == "#"):
                         
                        square_count +=1
ic(square_count)