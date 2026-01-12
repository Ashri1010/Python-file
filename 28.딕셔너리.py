#리스트 1차원 2차원
#딕셔너리
person = {"name1" : "강승현", "age" : 29, "s" : [1,2,3]} #이름 : 값 키 : 값
print(person)
print(person["name1"])
print(type(person["s"])) 
student = {"name" : "강승현", "age" : 29, "grade" : 3}
print("이름:", student["name"])

person["name1"] = "홍길동"
person["이름"] = "허난설헌"
person["age"] = 21
print(person) #없으면 추가

for i in person:
    print(i)         #key
    print(person[i]) #value

#여러 학생의 정보관리
students = [
    {"name" : "민수", "score" : 80},
    {"name" : "재형", "score" : 70},
    {"name" : "용주", "score" : 60},
]
for s in students:
    print(s["name"],s["score"])

total = 0
for s in students: #리스트 반복문 s = {"name" : "은혁", "score : 70"}
    total += s["score"]
print("평균점수 :", total/len(students))

student = {"name" : "강승현", "age" : 29, "grade" : 3}
if student["grade"] >= 3:
    student["result"] = "우수 학생"
else:
    student["result"] = "보통 학생"
print(student)

#keys / values / items 자주 사용
print(person.keys())
print(person.values())
print(person.items())

for k, v in person.items():
    print(k, v)

#딕셔너리 메서드
#값 가져오기
print(person.get("age"))
print(person.get("name1"))
#값 추가/갱신
print(person.update({"age":22,"city" : "seoul"}))
print(person)
#값 삭제1
a = person.pop("s")
print(a)
print(person)
#값 삭제2 - 완전 삭제
del person["이름"]
print(person)
#마지막 요소 삭제 - popitem()
""" k, v = person.popitem
print(k, v)
print(person) """
#전체 삭제 clear()
person.clear()
print(person)
print(len(person))
#포함여부 (키 기준) in
print("name1" in person)
print("age" in person)