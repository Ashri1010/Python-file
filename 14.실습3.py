##조건문
""" id = input("아이디를 입력해주세요 :")
password = input("비밀번호를 입력해주세요 :")

if password == "1234":
    print("로그인이 완료되었습니다.")
    사용금액 = int(input("전년 카드 사용액을 적어주세요 :"))
    if 사용금액 >= 100000000:
        print("gold 등급입니다. 결제액의 5% 할인이 적용됩니다")
    elif 사용금액 >= 50000000:
        print("silver 등급입니다. 결제액의 3% 할인이 적용됩니다")
    else:
        print("Bronze 등급입니다. 결제액의 1% 할인이 적용됩니다")
else:
    print("패스워드를 확인해주세요") """

#다중, 중첩 조건문
#로그인 후 사용한 금액 input
#조건은 큰 것부터

#보유액 별 결과도출 / 반복 테스트
txt = "오늘 점심은 "
cash = int(input("현재 보유액을 적어주세요 :"))
if cash >= 20000:
    print(f"{txt}치킨이다!")
elif cash >= 10000:
    print(f"{txt}떡볶이다!")
else:
    print(f"{txt}굶는다!")
    