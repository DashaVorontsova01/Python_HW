
#Площадь квадрата

import math

def square(side):
    area = side * side
    if not isinstance(side, int):
        area = math.ceil(area)
    return area

# Примеры использования:
print(square(5))     # 25
print(square(2.5))   # 7 (6.25 округляется до 7)
print(square(3.1))   # 10 (9.61 округляется до 10)
