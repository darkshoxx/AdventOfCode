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
# helper

def find_cost(line):
    min_cost_found = False
    period = 0
    while not min_cost_found:
        period +=1
        if period == len(line):
            return period
        # for every remainder mod m you can have at most 1 colour
        classes = [None for _ in range(period)] # hopefully not that adress bug again
        classes_consistent = True
        for index, letter in enumerate(line):
            if letter != "?":
                offset = index % period
                if classes[offset] is None:
                    classes[offset] = letter
                else:
                    if classes[offset] != letter:
                        classes_consistent =  False
                        break
        if classes_consistent:
            min_cost_found = True
    return period


cost_total = 0
# iterate through all possible periods, then determine cost afterwards
for line in lines:
    cost_total += find_cost(line)

ic(cost_total)

# part 2
# remove linebreaks
full = "".join(lines)
ic(full)
ic(len(full))
cost = find_cost(full)
ic(cost)
