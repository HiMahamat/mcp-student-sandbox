import math

"""
Bu modül, ax^2 + bx + c = 0 formundaki denklemlerin 
köklerini hesaplayan bir ikinci derece denklem çözücüdür.
"""
def fn_x(a, b, c):
    d = b**2 - 4*a*c
    if d < 0: return None
    return ((-b + math.sqrt(d))/(2*a), (-b - math.sqrt(d))/(2*a))