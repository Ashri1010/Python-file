#셋 set
#생성/출력 (중복 제거 + 순서 없음)
s = {10, 20, 20, 30}
print(s)

#값추가
s.add(40)
#여러값추가 - update()
s.update([10,20,30,50])

#값 삭제 1 - remove(), 없는 값 에러
s. remove(30)
print(s)
#값 삭제 2 - discare()
s.discard(99) #없으면 무시
#값 삭제 3 - pop() 임의의 값 삭제 후 반환
x = s.pop()
print(x)
print(s)
#전체삭제
#s.clear


names = ["민수", "철수", "민수", "영희"]
unique = set(names)
print(unique)
#a = list((10,20,30))

#집합 연신
a = {1,2,3}
b = {4,5,6}
print(a | b) #합집합 or
print(a & b) #교집합 and
print(a - b) #차집합 not
print(a ^ b) #대칭차집합 xor

print("" or "문자") #앞이 비어있으면 뒤를 선택
print("문" or "문자") #앞이 있으면 앞을 선택
print(0 and 999) #앞이 false면 앞을 반환
print(10 and 999) #앞이 true면 뒤를 반환

#좌석 배치 변경 전/후
before = {("A",1)("A",2)("B",1)}
after = {("A",1)("A",1)("B",2)}
print("공통 좌석 :", before & after)
print("사라진 좌석 :", before - after)
print("추가된 좌석 :", after - before)
print("변경된 좌석 :", before ^ after)
