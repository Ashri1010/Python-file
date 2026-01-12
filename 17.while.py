#while문 - 될 때 까지
count = 0
while count <=5:
    print(count)
    count +=1

""" while count <=5:
    count +=1
    print(count) """

num = 1
while True:
    if num == 5:
        break
    print(num)
    num +=1

# while문을 사용
# 1을 누르면 "게임 시작"
# 2를 누르면 "게임 종료" - while 종료

while True:
    num = int(input("게임을 시작하시겠습니까? '(1 or 2)'"))
    if num == 1:
        print("게임시작")
    elif num == 2:
        print("종료하겠습니다.")
        break

