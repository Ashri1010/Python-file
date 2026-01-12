#형 변환
c = 2026
a = int(input("태어난 연도를 입력하세요 : ")) #문자
#b = input("나이를 입력하세요 : ") #문자
#print(a, b)
print(f"제가 태어난 연도는 {a}이구요, 제 나이는 {c-a}입니다")
#문자 > 숫자
#int(age) float(age)
#숫자 > 문자
#age = 20 str(age)
age = c-a
print(age)
print(type(age))
print(float(age))
print(type(float(age)))