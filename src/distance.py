
import math


def calculate_distance(node1, node2):

    x1, y1 = node1
    x2, y2 = node2

    distance = math.sqrt(
        (x2 - x1) ** 2 + (y2 - y1) ** 2
    )

    return distance
