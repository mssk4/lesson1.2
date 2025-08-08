num_1 = int(input())
num_2 = int(input())
num_3 = int(input())
num_4 = int(input())
min_12 = 0
min_34 = 0
if num_1 > num_2:
    min_12 = num_2
else:
    min_12 = num_1
if num_3 > num_4:
    min_34 = num_4
else:
    min_34 = num_3
if min_12 > min_34:
    print(min_34)
else:
    print(min_12)