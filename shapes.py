from abc import ABC, abstractmethod
import random
import math

class Shape3D(ABC):

    @abstractmethod
    def surface_area(self):
        pass

    @abstractmethod
    def volume(self):
        pass


class Sphere(Shape3D):
    def __init__(self, radius):
        self.radius = radius

    def surface_area(self):
        return 4 * math.pi * self.radius ** 2

    def volume(self):
        return (4/3) * math.pi * self.radius ** 3


class Cylinder(Shape3D):
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height

    def surface_area(self):
        return 2 * math.pi * self.radius * (self.radius + self.height)

    def volume(self):
        return math.pi * self.radius ** 2 * self.height


class Cube(Shape3D):
    def __init__(self, side):
        self.side = side

    def surface_area(self):
        return 6 * self.side ** 2

    def volume(self):
        return self.side ** 3


def generate_random_shapes(n=10):
    shapes = []

    for _ in range(n):
        shape_type = random.choice(["Sphere", "Cylinder", "Cube"])

        if shape_type == "Sphere":
            r = random.randint(1, 10)
            shapes.append(Sphere(r))

        elif shape_type == "Cylinder":
            r = random.randint(1, 10)
            h = random.randint(5, 20)
            shapes.append(Cylinder(r, h))

        else:
            a = random.randint(1, 10)
            shapes.append(Cube(a))

    return shapes


def display_shapes(shapes):
    print(f"{'Shape':<10} {'Surface Area':<20} {'Volume':<20}")
    print("-" * 50)

    for shape in shapes:
        name = shape.__class__.__name__
        sa = shape.surface_area()
        vol = shape.volume()

        print(f"{name:<10} {sa:<20.2f} {vol:<20.2f}")


if __name__ == "__main__":
    shapes = generate_random_shapes(10)
    display_shapes(shapes)