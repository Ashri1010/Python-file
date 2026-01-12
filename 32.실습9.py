import random
rank_a = []
rank_b = []
rank_c = []


#게임
def game(i,r): #r 변수가 숫자 였을 때는 오류 가능성이 있음.
    h = random.randint(1,i)
    cnt=0
    while True:
        cnt += 1
        if cnt == 6:
            hint = input("힌트를 보시겠습니까? Y/N")
            if hint == "Y" and h % 2 == 0:
                print("짝수입니다!")
            elif hint == "Y" and h % 2 != 0:
                print("홀수입니다!")
            else:
                continue                
        quiz = int(input(f"과연 정답은 <1~{i}>?"))
        if quiz > h:
            print("다운!")
        elif quiz < h:
            print("업!")
        else:
            print(f"정답입니다! {h}였고, 시도횟수는 {cnt}였습니다!")
            name = input("이름을 입력해주세요")
            r.append([cnt, name]) # 현재는 리스트 구문이라서 정상작동, 숫자이면 오류 날 수도 있음.
            retry = input("다시 도전 (Y/N)?")
            if retry == "Y":
                print("게임을 계속하겠습니다.")
                h = random.randint(1,i)
                cnt=0
                continue
            else:
                print("종료하겠습니다.")
                break

#랭킹
def view(f):
    f.sort(reverse=False)
    for i in range (0,min(5, len(f))):
        print(f"{i+1} 등, {f[i][1]}, {f[i][0]}회")

#실행
while True:
    num = int(input("1)게임시작 2)랭킹보기 3)도움말 4)관리자모드 5)게임종료"))
    if num == 1:
        level = input("난이도를 선택하겠습니다. a.쉬움(1~50) b.보통(1~100) c.어려움(1~500)")
        if level == "a":
            game(50, rank_a)
        elif level == "b":
            game(100, rank_b)
        elif level == "c":
            game(500, rank_c)
    
    elif num == 2:
        level = input("난이도를 선택해주세요 a.쉬움 b.보통 c.어려움")
        if level == "a":
            view(rank_a)
        elif level == "b":
            view(rank_b)
        elif level == "c":
            view(rank_c)
    
    elif num == 3:
        print("1.게임시작 - 게임시작 후 난이도를 선택하면 게임이 실행됩니다.")
        print("2.랭킹보기 - 저장 된 랭킹을 보여줍니다.")
        print("4.관리자 모드 - 게임이 너무 쉬우신가요? 도전해보세요")
        print("5.게임종료 - 게임을 종료합니다.")


    elif num == 4:
        h = random.randint(1,1000)
        print("어려움 모드의 난이도가 상승했습니다.")

    elif num == 5:
        print("종료하겠습니다.")
        break