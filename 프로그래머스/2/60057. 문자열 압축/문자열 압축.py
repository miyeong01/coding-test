# 1개 이상 단위로 문자열을 잘라 압축하여 표현한 문자열 중 가장 짧은 것의 길이 출력 
# 문자열 길이의 절반 단위까지만 잘라 보면 됨.

def solution(s):
    answer = len(s)
    for i in range(1, len(s)//2+1):
        zip_s = ''
        first = s[:i]
        count = 1
        for j in range(i, len(s), i):
            if first != s[j:j+i]:
                if count == 1:
                    zip_s += first
                else:
                    zip_s += str(count) + first
                first = s[j:j+i]
                count = 1
            else:
                count += 1
        
        if count == 1:
            zip_s += first
        else:
            zip_s += str(count) + first
        
        if answer > len(zip_s):
            answer = len(zip_s)
                     
    return answer