import math
def cube(side):
    return side ** 3

def sphere(radius):
    return (4/3) * math.pi * radius ** 3

def cylinder(radius, height):
    return math.pi * radius ** 2 * height

def cone(radius, height):
    return (1/3) * math.pi * radius ** 2 * height

def cuboid(length, width, height):
    return length * width * height