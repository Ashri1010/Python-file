#전역/지역

x = 10 #전역
def func():
    y = 5 #지역
    print(x)
    print(y)
    return y

#실행불가
""" def func1():
    x = x + 1
    return x
func1() """
#실행가능
x = 10
def func():
    return x +1
func()

#immutable(변경 할 수 없는) vs mutable(변경 할 수 있는)
#immutable
#숫자, 문자, 튜플
#mutable
#리스트, 딕셔너리, 셋

data1 = {"x":10}
def func3(s):
    s["x"]+=1
func3(data1)
print(data1) #원본 수정 상태로 출력

#원본 유지 o
data2 = {"x":10}
def func4(s):
    data3 = s.copy() #얕은 복사
    data3["x"] += 1
    return data3
new_data = func4(data2)
print(data2)    #원본
print(new_data) #수정본