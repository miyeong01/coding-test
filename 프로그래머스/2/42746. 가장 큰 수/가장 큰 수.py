# 0 또는 양의 정수가 주어졌을 때, 정수를 이어 붙여 만들 수 있는 가장 큰 수 찾기
# 문자열로 정답 출력

def solution(numbers):
    numbers = list(map(str, numbers))
    numbers.sort(key = lambda x:(x * 4)[:4], reverse=True)
    
    if str("".join(numbers))[0] == "0":
        return "0"
    
    return str("".join(numbers))