import random

print("Archery Target Simulation")

for i in range(10):

    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)

    print("Arrow", i + 1)
    print("X Coordinate:", x)
    print("Y Coordinate:", y)

    if x**2 + y**2 <= 1:
        print("Result: HIT")
    else:
        print("Result: MISS")

    print("-------------------")
