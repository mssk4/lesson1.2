num_1 = int(input())
num_2 = int(input())
num_3 = int(input())
num_4 = int(input())
max_12 = 0
max_34 = 0
if num_1 > num_2:
    max_12 = num_1
else:
    max_12 = num_2
if num_3 > num_4:
    max_34 = num_3
else:
    max_34 = num_4
if max_12 > max_34:
    print(max_12)
else:
    print(max_34)