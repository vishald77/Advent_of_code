# Advent of Code

This repository contains Python solutions and practice problems for Advent of Code.

## Requirements

- Python 3

## Run a solution

From the repository directory, run:

```bash
python3 Day1.py
python3 Day2.py
python3 Day5.py
python3 Day6.py
```

`Day1.py` reads its input from `list.txt`, which should be in the repository directory.
`Day2.py` contains its waypoint pattern and program directly in the script.
`Day6.py` reads graph connections from `input.txt`, which should be in the repository directory.

## Day 1

`Day1.py` reads integer values from `list.txt`, finds the three most frequently used numbers, and prints their product. It also finds the three least frequently used numbers and prints their product.

## Day 2

`Day2.py` rearranges the program's waypoint-color instructions to maximize the robot's travel distance on the repeating `roygbv` waypoint pattern. It prints the optimized program and the total distance traveled.

## Day 5

`Day5.py` explores numbers reachable by applying nine keypad operations, tracking transitions in a frontier set. It limits results to numbers with at most four digits and prints both the number of distinct reachable values and their sum.

## Day 6

`Day6.py` reads a graph from `input.txt`, performs breadth-first searches from every node, and finds the centre node with the minimum eccentricity. It prints the centre node and its eccentricity.
