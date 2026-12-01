from pathlib import Path
from collections import Counter

list_l = [
    int(value)
    for value in Path("list.txt").read_text().splitlines()
    if value.strip()
]

top_three = Counter(list_l).most_common(3)
print(top_three)

Multiply_top = print(top_three[0][0] * top_three[1][0] * top_three[2][0])


bottom_three= Counter(list_l).most_common()[-3:] 
print(bottom_three)

Multiply_bottom = print(bottom_three[0][0] * bottom_three[1][0] * bottom_three[2][0])