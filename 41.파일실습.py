import random
import os

rank_a = []
rank_b = []
rank_c = []

filename = "ranking.txt"
# 1) 파일 없으면 생성
if not os.path.exists(filename):
    f = open(filename, "w", encoding="utf-8")
    f.close()

# 2) 파일에서 랭킹 불러오기 -> [[tries, name], [tries, name], ...]
ranking = []

f = open(filename, "r", encoding="utf-8")
lines = f.readlines()
f.close()

for line in lines:
    line = line.strip()  # 줄 끝 개행 제거
    if line == "":
        continue

    parts = line.split(",")   # ["3", "철수"]
    if len(parts) != 3:
        continue

    level = parts[0].strip()
    tries_str = parts[1].strip()
    name = parts[2].strip()

    if not tries_str.isdigit():
        continue

    tries = int(tries_str)

    if level == "a":
        rank_a.append([tries, name])
    elif level == "b":
        rank_b.append([tries, name])
    elif level == "c":
        rank_c.append([tries, name])

#난이도 지정함수
def degree():
    while True :
        level = input("난이도를 선택해주세요. a.쉬움(1~50) b.보통(1~100) c.어려움(1~500)").lower() #난이도 선택 및 lower로 오류 방지
        if level == "a":    
            return 50, rank_a, "a"
        elif level == "b":
            return 100, rank_b, "b"
        elif level == "c":
            return 500, rank_c, "c"
        else:
            print("a, b, c 중에서 선택해주세요") # a, b, c 이외의 선택 시 오류 방지, while 구문 사용
                                                                                                                           
#게임 지정함수
def game(i,r, level): #r 변수가 숫자 였을 때는 오류 가능성이 있음. -> tip
    h = random.randint(1,i) # 난이도 함수에서 받아오는 i로 max number 지정
    cnt=0                   # 힌트 및 순위 지정을 위한 시도 횟수, 게임 시작 시 시도횟수는 = 0
    while True:             # 맞출 때까지 아래 구문 반복
        cnt += 1            # 구문 시작 시 시도회수 1 증가
        if cnt == 6:        # 시도횟수 6회 째에 힌트 event 발생
            hint = input("힌트를 보시겠습니까? Y/N").upper()
            if hint == "Y" and h % 2 == 0:        # 정답이 짝수인지 판별
                print("짝수입니다!")
            elif hint == "Y" and h % 2 != 0:      # 정답이 홀수인지 판별
                print("홀수입니다!")
            else:
                continue                          # 그 외 힌트를 공개하지 않고 그대로 진행         
        quiz = int(input(f"과연 정답은 <1~{i}>?"))  # 위에서 받아온 i로 문장 형성
        if quiz > h:
            print("다운!")
        elif quiz < h:
            print("업!")
        else:
            print(f"정답입니다! {h}였고, 시도횟수는 {cnt}였습니다!") # h = 정답 (random 함수), cnt는 랜덤함수 아래에 다시 시도할 때마 추가됨
            name = input("이름을 입력해주세요")
            r.append([cnt, name]) # 현재는 리스트 구문이라서 정상작동, 숫자이면 오류 날 수도 있음. -> tip
            f = open(filename, "a", encoding="utf-8")
            f.write(f"{level},{cnt},{name}\n")
            f.close()
            retry = input("다시 도전 (Y/N)?").upper()
            if retry == "Y":
                print("게임을 계속하겠습니다.")
                h = random.randint(1,i)   #해당 랜덤 함수 없을 시 위에서 받은 정답과 동일함
                cnt=0                     # 시도횟수 초기화
                continue
            else:
                print("종료하겠습니다.")
                break

#랭킹 지정함수
def view(f):
    f.sort(reverse=False)                           # 위에서 저장된 랭킹 r(rank_a,b,c)을 불러와서 정렬 
    for i in range (0,min(5, len(f))):              # 저장된 랭킹 혹은 5 둘 중에 작은 값까지 반복
        print(f"{i+1} 등, {f[i][1]}, {f[i][0]}회")   # 저장된 리스트의 이름, 시도 횟수
                
#게임실행
while True:
    num = int(input("1)게임시작 2)랭킹보기 3)도움말 4)관리자모드 5)게임종료"))
    if num == 1:
        i, r, level = degree()    # i, r을 지정 return 값으로 지정
        game(i,r, level)          # 위에서 받은 i, r값으로 게임의 숫자 값, 랭킹 a,b,c 지정
    
    elif num == 2:
        _, r,_ = degree()    # i가 필요없어서 제외
        view(r)

    elif num == 3:
        print("1.게임시작 - 게임시작 후 난이도를 선택하면 게임이 실행됩니다.")
        print("2.랭킹보기 - 저장 된 랭킹을 보여줍니다.")
        print("4.관리자 모드 - 게임이 너무 쉬우신가요? 도전해보세요")
        print("5.게임종료 - 게임을 종료합니다.")

    elif num == 4: # 미구현
        h = random.randint(1,1000)
        print("어려움 모드의 난이도가 상승했습니다.")

    elif num == 5:
        print("종료하겠습니다.")
        break