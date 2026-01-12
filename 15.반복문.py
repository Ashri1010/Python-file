#반복문
""" for 변수 in 반복횟수/범위:
    print(변수) """

#숫자반환
for i in range(5): # 0부터 시작한 갯수
    print(i)

#문자반복
for i in range(5):
    print("안녕하세요")

for i in range(5):
    print(f"{i+1}위입니다.")

for i in range(1,6): #(start, end - 아래의 명령 실행X)
    print(f"{i}위입니다.")

#300, 400, 500
for i in range(3,6):
    print(i*100,end="")

for i in range(300,600,100):
    print(i) #step

#3의 배수 출력 - step, if

#step
for i in range(3,100,3):
    print(i)
#if
""" for i in range(1,100):
    if i % 3 == 0:
        print(i) """

#for문은 하나만 1개만 / input("몇 층 찍으실건가요")
""" 
*
**
****
*****

*****
 ****
  ***
   **
    *

    *
   ***
  *****
 *******
********* """

floor = int(input("몇 층으로 하시겠습니까?"))
for i in range(1,floor+1):
    print("*"*i)

floor = int(input("몇 층으로 하시겠습니까?"))
for i in range(1,floor+1):
    print(" "*(i-1)+"*"*(floor+1-i))

floor = int(input("몇 층으로 하시겠습니까?"))
for i in range(1,floor+1):
    print(" "*(floor-i)+"*"*(i*2-1))
