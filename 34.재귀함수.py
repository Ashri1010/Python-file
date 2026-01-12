#재귀함수
#팩토리얼

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)
    
print(factorial(5))  # 120

""" 5 * factoral(5-1) 
4 * factoral(4-1) 
3 * factoral(3-1) 
2 * factoral(2-1)
factoral(1) """

""" #나쁜 예
def calc_and_print(scores):
    avg = sum(scores) / len(scores)
    print("평균:", avg)

#좋은 예 (연산과 출력을 따로)
def calc_avg(scores):
    return sum(scores) / len(scores)

def print_avg(avg):
    print("평균:", avg)

avg = calc_avg(scores)
print_avg(avg) """