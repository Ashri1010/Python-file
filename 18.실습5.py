#중첩 for문
for table in range (2,5):
    print(table, "단")
    for i in range(1,10):
        print(f"{table} x {i} = {table*i}")


""" floor = int(input("몇 층으로 하시겠습니까?"))
for i in range(1,floor+1):
    print("*"*i)

floor = int(input("몇 층으로 하시겠습니까?"))
for i in range(1,floor+1):
    print(" "*(i-1)+"*"*(floor+1-i))

floor = int(input("몇 층으로 하시겠습니까?"))
for i in range(1,floor+1):
    print(" "*(floor-i)+"*"*(i*2-1)) """

""" lay = int(input("층수를 입력하세요: "))
for i in range(lay+1):
    print("*"*(i) , end="")
    for j in range(i+1):
        print(" ", end="")
    print()

print()
for i in range(lay,0,-1):
    print(" "*(lay+1-i), end="")
    for j in range(i):
        print("*", end="")
    print()
print()


for i in range(lay):
    print(" "*(lay+1-i), end="")
    for j in range(2*i+1):
        print("*", end="")
    print()
 """
floor = int(input("층수를 입력하세요: "))
for i in range(0,floor+1):
    print("*"*(i) , end="")
    for j in range(i+1):
        print("",end="")
    print()

for i in range(1,floor+1):
    print(" " * (i-1) + "*" * (floor - i+1),end="")
    for j in range(i):
        print("", end="")
    print()

for i in range(1,floor+1):
    print(" "*(floor-i)+"*"*(i*2-1),end="")
    for j in range(i*2+1):
        print("",end="")
    print()


""" floor = int(input("층수를 입력하세요: "))

for i in range(1, floor + 1):
    print("*" * i)

for i in range(floor):
    print(" " * i + "*" * (floor - i))

for i in range(1, floor + 1):
    print(" " * (floor - i) + "*" * (i * 2 - 1)) """