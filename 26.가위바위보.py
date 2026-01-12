#가위 바위 보
#1.게임시작 (1.3판 2선승제 2.단일 게임) 2.게임종료
#심화 묵찌빠

import random
c = ["가위", "바위", "보"]

while True:
    menu = int(input("1.게임시작 2.종료"))
    
    if menu == 2:
        print("종료하겠습니다")
        break

    elif menu == 1:
        game = int(input("1.3판 2선 2.단판"))
        if game == 1:
            win = []
            lose = []
            while len(win) < 2 and len(lose) < 2:
                user = int(input("1.가위 2.바위 3.보"))
                a = random.choice(c)
                print(a)
                if user == 1:
                    if a == "가위":
                        print("무승부입니다.")
                    elif a == "바위":
                        print("패배입니다.")
                        lose.append(user)
                    elif a == "보":
                        print("승리입니다.")
                        win.append(user)

                if user == 2:
                    if a == "바위":
                        print("무승부입니다.")
                    elif a == "보":
                        print("패배입니다.")
                        lose.append(user)
                    elif a == "가위":
                        print("승리입니다.")
                        win.append(user)

                if user == 3:
                    if a == "보":
                        print("무승부입니다.")
                    elif a == "가위":
                        print("패배입니다.")
                        lose.append(user)
                    elif a == "바위":
                        print("승리입니다.")
                        win.append(user)
            if len(win) > len(lose):
                print("이겼습니다!")
            elif len(lose) > len(win):
                print("패배...다시 도전 할까요?")
            print(f"{len(win)}승 {len(lose)}패 입니다.")
        # 반복, 단판
        elif game == 2:
            while True:
                a = random.choice(c)
                user = int(input("1.가위 2.바위 3.보"))
                print(a)
                if user == 1:
                    if a == "가위":
                        print("무승부입니다.")
                    elif a == "바위":
                        print("패배입니다.")
                        break
                    elif a == "보":
                        print("승리입니다.")
                        break

                if user == 2:
                    if a == "바위":
                        print("무승부입니다.")
                    elif a == "보":
                        print("패배입니다.")
                        break
                    elif a == "가위":
                        print("승리입니다.")
                        break

                if user == 3:
                    if a == "보":
                        print("무승부입니다.")
                    elif a == "가위":
                        print("패배입니다.")
                        break
                    elif a == "바위":
                        print("승리입니다.")
                        break
