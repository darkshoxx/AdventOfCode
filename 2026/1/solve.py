from icecream import ic
from math import prod
from pathlib import Path
HERE = Path(__file__).parent
INPUT = HERE / "input.txt"

with open(INPUT, "r") as file_obj:
    full = file_obj.read()
    file_obj.seek(0)
    lines = file_obj.readlines()
print(lines)

transformed_lines = [int(item.strip("/n")) for item in lines]

print(transformed_lines)

# Part 1
# make manual histogram
histogram = {}
for item in transformed_lines:
    if item in histogram:
        histogram[item] += 1
    else:
        histogram[item] = 0
ic(histogram)
ordered_list = []
for key, value in histogram.items():
    if not ordered_list:
        ordered_list.append((key, value))
    else:
        inserted = False
        for i, pair in enumerate(ordered_list):
            if value > pair[1]:
                ordered_list.insert(i, (key, value))
                inserted = True
                break
        if not inserted:
            ordered_list.append( (key, value))
ic(ordered_list)
top_three = ordered_list[0:3]
solution_1 = prod(item[0] for item in top_three)
ic(top_three)
ic(solution_1)

# Part 2

bottom_three = ordered_list[-3:]
ic(bottom_three)
solution_2 = prod(item[0] for item in bottom_three)
ic(solution_2)