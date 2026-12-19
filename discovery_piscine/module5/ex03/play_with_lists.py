#!/usr/bin/env python3

Original = [2, 8, 9, 48, 8, 22, -12, 2]
new = []
for numbers in Original:
    if numbers >5:
        new.append(numbers + 2)
print(f"Original list: {Original}")
print(f"New list: {set(new)}")