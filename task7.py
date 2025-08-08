a = int(input())
b = int(input())
c = int(input())
d = int(input())
if (b < c) or (d < a):
    print(0)
if (c >= a) and (b >= d):
    print(d - c + 1)
if (a >= c) and (d >= b):
    print(b - a + 1)
if (a <= c <= b) and (d >= b):
    print(b - c + 1)
if (a <= d <= b) and (a >= c):
    print(d - a + 1)
