#구구단
#for문 사용
#input을 사용하여 단 수 지정
#출력 2 X 1 = 2 ...

table = int(input("몇 단입니까?"))
for i in range(1,10):
    print(f"{table} x {i} = {table*i}")