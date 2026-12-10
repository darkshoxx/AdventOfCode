
import math
from pathlib import Path

from icecream import ic

HERE = Path(__file__).parent
INPUT = HERE / "input_small.txt"

with open(INPUT, "r") as file_obj:
    full = file_obj.read()
    file_obj.seek(0)
    lines = file_obj.readlines()
lines = [line.strip("\n") for line in lines]
fullsinglestring = full = "".join(lines)

blocks = {1:[], 2:[], 3:[]}
current_block =1
for line in lines:
    while line!='':
        blocks[current_block].append(line)
    current_block+=1
ic(blocks)
