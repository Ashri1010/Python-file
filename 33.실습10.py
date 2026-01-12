#게임 def main(), ask(), input( 입력/출력/게임/메뉴)

import random
history = []

def superball(n):
    while len(n) < 6:
        a = random.randint(1,45)
        if a not in n:
            n.append(a)
        n.sort()
    history.append(n)
    for i in range (len(n)):
        print(n[i], end = " ")
    print()


while True:
    menu = int(input("1.추첨 2.이력보기 3.종료"))

    if menu == 3:
        print("종료하겠습니다")
        break

    while True:
        if menu == 1:
            auto = int(input("1.자동 2.수동"))
            if auto == 1:
                lotto = []
                superball(lotto)
                break
            elif auto == 2:
                num = []
                while True:
                    choice = int(input("원하는 숫자를 입력해 주세요. 종료는 0번"))
                    if choice == 0:
                        break
                    else:
                        num.append(choice)
                        continue
                superball(num)
                break


        elif menu == 2:
            for i in range (len(history)):
                print(f"{i+1} 회 {history[i]}")
            break