from icecream import ic
from pathlib import Path
HERE = Path(__file__).parent
INPUT = HERE / "input.txt"

with open(INPUT, "r") as file_obj:
    full = file_obj.read()
    file_obj.seek(0)
    lines = file_obj.readlines()

ic(full)
## Part 1
letter_to_num = {
    "r":1,
    "o":2,
    "y":3,
    "g":4,
    "b":5,
    "v":6
}
num_to_letter = {
    1:"r",
    2:"o",
    3:"y",
    4:"g",
    5:"b",
    6:"v"
}
def let_dist(source, target):
    naive_dist = (target - source) % 6
    if not naive_dist:
        return 6
    return naive_dist

dist = 0
position = 1
for letter in full:
    target = letter_to_num[letter]
    dist += let_dist(position, target)
    position = target

ic(dist)
## part 2
histogram = {}
for letter in full:
    if letter in histogram:
        histogram[letter] += 1
    else:
        histogram[letter] = 1

ic(histogram)

solution = 0
solution += histogram["r"]*6 
solution += 5 + (histogram["v"]-1)*6 
solution += 5 + (histogram["b"]-1)*6 
solution += 5 + (histogram["g"]-1)*6 
# solution += 5 + (histogram["y"]-1)*6 
solution += 5 + (histogram["o"]-1)*6
solution -= 1

ic(solution)
