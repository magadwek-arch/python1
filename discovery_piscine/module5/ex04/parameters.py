#!/usr/bin/env python3

parameter = input()
if parameter == 0:
    print(f"Number of parameters:0")
else:
    print(f"Number of parameters: + {len(parameter.split())}")

