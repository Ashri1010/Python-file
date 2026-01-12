#자료구조 - 리스트/튜플/딕셔너리/셋
""" nums = [1,2,3] #리스트 : 순서가 있고, 값을 바꿀 수 있다(추가가능).
nums = (1,2,3) #튜플 : 순서가 있지만 값을 바꿀 수 없다(추가불가).
Person = {"name1": "김병철", "name2" : "홍길동"} #딕셔너리 : 이름:값(키:값)
u = {1,2,3} #셋 : 중복을 허용하지 않음

#리스트
nums = [1,2,3]
print(nums)
print(nums[0]) #1 인덱스번호
#값 변경
nums[2] = 25
print(nums)
nums2 = [22,58,46]
print(nums+nums2)
print(nums*3)
print(type(nums))
#구조 변경 - 리스트 반복문
for n in nums2:
    print(n*3)

for n in range(len(nums2)): #3 0 1 2
    print(n*4) """

#리스트 슬라이싱
nums = [10,20,30,40,50]
print(nums[1:4]) # for문 range 참고
print(nums[:4])
print(nums[1:])
print(nums[::2])
print(nums[::-1])

scores = [70, 75, 65, 43, 14] # -3 -2 -1 0 1 2 3 4
r_scores = scores[-3:]
print(r_scores) #최근 점수를 받겠다
[70, 75, 65, 43, 14] #시간복잡도 공간복잡도

#리스트 메서드 - 도구, 방법
#리스트. 메서드()
nums = []
#nums = 0
nums.append("강승현")
nums.append(29)
nums.append([10,20])
print(nums) #순서대로
#2차원 리스트 ['강승현', 29, [10, 20]] 0, 1, 2
print(nums[2][1])
nums.insert(0, 69)
print(nums)
nums.extend([10, 20])
print(nums)

for s in scores:
    if s >= 75:
        nums.append(s)
print(nums)

#삭제 [69, '강승현', 29, [10, 20], 10, 20, 75]
nums.remove(20) #지정 값 삭제
print(nums)

#삭제2 - pop() 인덱스로 삭제 및 변환
last = nums.pop(3) #[10, 20], 저장 후 삭제
print(last)
print(nums)

#삭제3
del nums[0] #그냥 삭제
print(nums)

#삭제4
""" nums.clear()
print(nums) """

#리스트 길이 확인 - len
print(len(nums)) # 정수 - range(len*)
#개수(탐색) - count
print(nums.count(29))
#위치 찾기(탐색) - index
print(nums.index(29))

#순서정렬 - sort()
nums = [30, 10, 20]
nums.sort(reverse=False) #false 오름차순 / true 내림차순
#뒤집기 - reverse()
nums.reverse() # 뒤집기
print(nums)