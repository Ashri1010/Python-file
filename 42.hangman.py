import random
import os

file_easy = "hangman_fruits.txt"
file_normal = "hangman_animals.txt"
file_hard = "hangman_IT.txt"

rankfile = "ranking_hangman"
if not os.path.exists(rankfile):
    f = open(rankfile, "w", encoding="utf-8") #write
    f.close()

#단어 불러오기
def load_word(file_path):
    word = []
    f = open(file_path, "r", encoding="utf-8") #read
    lines = f.readlines()
    f.close()

    for line in lines:
        w = line.strip()
        if w == "":
            continue
        word.append(w)
    return random.choice(word)

""" answer = load_word(file_easy) 확인용
print(answer) """

#게임함수
def game(a):
    correct = load_word(a)
    cnt = 10
    try_user = []
    while True:
        if cnt == 0:
            print(f"실패하셨습니다! 정답은 {correct}였습니다!")
            break
        display = []
        for d in correct:
            if d in try_user:
                display.append(d)
            else:
                display.append("_")
        if "_" not in display:
            print("생존입니다.")
            name = input("이름을 입력해주세요")
            f = open(rankfile, "a", encoding="utf-8")
            f.write(f"{level},{10-cnt},{name}\n")
            f.close()
            break
        print(f"[단어] {"".join(display)}")
        print(f"[남은 목숨] {cnt}")
        print(f"[시도한 글자] {try_user}")
        answer = input("글자입력(1개)").lower()
        if answer in try_user:
            print("이미 시도한 글자입니다.")
            continue
        elif len(answer) == 1 and answer.isalpha():
            try_user.append(answer)
            if answer in correct :
                print("맞췄습니다.")
            else:
                print("틀렸습니다.")
                cnt -= 1
        else:
            print("한 글자의 알파벳만 입력해주세요")
            continue

#게임메뉴
while True:
    menu = int(input("1.게임시작 2.랭킹보기 3. 규칙보기(Help) 4.관리자모드 5. 종료"))

#5.게임 종료
    if menu == 5:
        print("종료하겠습니다.")
        break

#1. 게임시작
    elif menu == 1:
        level = int(input("1.과일 2.동물 3.IT"))
        if level == 1:
            game(file_easy)
        elif level == 2:
            game(file_normal)
        elif level == 3:
            game(file_hard)

#2. 랭킹
    elif menu == 2:
        f = open(rankfile, "r", encoding="utf-8")
        lines = f.readlines()
        f.close()

        rank_list = []

        for line in lines:
            line = line.strip()
            if line == "":          # 빈 줄 건너뛰기
                continue

            parts = line.split(",") # ["레벨", "시도횟수", "이름"]
            if len(parts) != 3:
                continue

            level_str = parts[0]
            tries_str = parts[1]
            name = parts[2]

            # 숫자로 바꿀 수 없는 경우는 건너뜀 (안전장치)
            if not tries_str.isdigit():
                continue

            level = int(level_str)
            tries = int(tries_str)

            # [시도횟수, 레벨, 이름] 순서로 저장 → 시도횟수 기준 정렬됨
            rank_list.append([tries, level, name])

        # 3) 랭킹 데이터 없으면 메시지 후 메뉴로 복귀
        if len(rank_list) == 0:
            print("랭킹 데이터가 없습니다.")
            continue

        # 4) 시도횟수 기준 오름차순 정렬
        rank_list.sort()   # 첫 번째 값(tries) 기준으로 정렬됨

        # 5) 상위 5명까지만 출력
        print("=== 랭킹 (최대 5명) ===")
        for i in range(0, min(10, len(rank_list))):
            tries = rank_list[i][0]
            level = rank_list[i][1]
            name = rank_list[i][2]
            print(f"{i+1}등: {name}, {tries}회 시도, 난이도 {level}")


