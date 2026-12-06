
# buttons = [
#     "div3", "mul5", "mul8", "bksp",
#     "append9", "replace1to9", "append2",
#     "oct", "replace0to3"
# ]

# def press(n, button):
#     s = str(n)

#     if button == "div3":
#         return n // 3
#     elif button == "mul5":
#         return n * 5
#     elif button == "mul8":
#         return n * 8
#     elif button == "bksp":
#         return int(s[:-1]) if len(s) > 1 else 0
#     elif button == "append9":
#         return int(s + "9") if n else 9
#     elif button == "append2":
#         return int(s + "2") if n else 2
#     elif button == "replace1to9":
#         return int(s.replace("1", "9"))
#     elif button == "oct":
#         return int(oct(n)[2:])
#     elif button == "replace0to3":
#         return int(s.replace("0", "3"))

# reachable = {0}

# for _ in range(3):
#     next_values = set()

#     for n in reachable:
#         for button in buttons:
#             next_values.add(press(n, button))

#     reachable.update(next_values)

# print("Distinct numbers:", len(reachable))
# print("Sum:", sum(reachable))




buttons = [
    "div3", "mul5", "mul8", "bksp",
    "append9", "replace1to9", "append2",
    "oct", "replace0to3"
]

def press(n, button):
    s = str(n)

    if button == "div3":
        result = n // 3
    elif button == "mul5":
        result = n * 5
    elif button == "mul8":
        result = n * 8
    elif button == "bksp":
        result = int(s[:-1]) if len(s) > 1 else 0
    elif button == "append9":
        result = int(s + "9") if n else 9
    elif button == "append2":
        result = int(s + "2") if n else 2
    elif button == "replace1to9":
        result = int(s.replace("1", "9"))
    elif button == "oct":
        result = int(oct(n)[2:])
    elif button == "replace0to3":
        result = int(s.replace("0", "3"))

    # Safety limit: if more than four digits,
    # the button does nothing.
    return result if result <= 9999 else n


reachable = {0}
frontier = {0}

while frontier:
    next_frontier = set()

    for number in frontier:
        for button in buttons:
            new_number = press(number, button)

            if new_number not in reachable:
                next_frontier.add(new_number)

    reachable.update(next_frontier)
    frontier = next_frontier

print("Distinct numbers:", len(reachable))
print("Sum:", sum(reachable))
