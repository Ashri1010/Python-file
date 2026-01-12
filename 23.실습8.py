#로또번호 추출기
#lotto append
#중복없이
#멤버쉽 연산자 in / not in
""" a = 40
b = [12,40,45]
if a in b: #포함 되어있다면
    print("있다!")
else:
    print("없다!")

if a not in b: #포함 되어 있지 않다면
    print("없다!")
    append()
else:
    print("있다!") """

# 1회 2회 3회...
# 정렬 sort
# int
# 1회 : 1 2 3 4 5 6
# 2회 : 2 23 24 41 42 43

import random
history = []

""" while True:
    menu = int(input("1.추첨 2.이력보기 3.종료"))

    if menu == 3:
        print("종료하겠습니다")
        break

    while True:
        if menu == 1:
            lotto = []
            while len(lotto) < 6:
                a = random.randint(1,45)
                if a not in lotto:
                    lotto.append(a)
                lotto.sort()
            history.append(lotto)
            for i in range (len(lotto)):
                print(lotto[i], end = " ")
            print()
            break

        elif menu == 2:
            for i in range (len(history)):
                print(f"{i+1} 회 {history[i]}")
            break """

#심화 - 자동, 수동 추가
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
                while len(lotto) < 6:
                    a = random.randint(1,45)
                    if a not in lotto:
                        lotto.append(a)
                    lotto.sort()
                history.append(lotto)
                for i in range (len(lotto)):
                    print(lotto[i], end = " ")
                print()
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

                while len(num) < 6:
                    a = random.randint(1,45)
                    if a not in num:
                        num.append(a)
                    num.sort()
                history.append(num)
                for i in range (len(num)):
                    print(num[i], end = " ")
                print()
                break


        elif menu == 2:
            for i in range (len(history)):
                print(f"{i+1} 회 {history[i]}")
            break