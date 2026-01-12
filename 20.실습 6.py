#내장/외장 라이브러리
import random #내장 라이브러리 
#a = random.randint(1,100) - 1~100까지 정수값 반환

#업앤다운
#값을 맞추면 "정답입니다! {}였고, 시도횟수는 {}이었습니다."

while True:
    a = random.randint(1,100)
    num = int(input("게임을 시작하시겠습니까? '(1 or 2)'"))
    if num == 1:
        print("게임시작")
        cnt=0
        while True:
            cnt +=1
            quiz = int(input("과연 정답은 <1~100>?"))
            if quiz > a:
                print("다운!")
            elif quiz < a:
                print("업!")
            else:
                print(f"정답입니다! {a}였고, 시도횟수는 {cnt}였습니다!")
                break
    elif num == 2:
        print("종료하겠습니다.")
        break
#cnt 수정!
    