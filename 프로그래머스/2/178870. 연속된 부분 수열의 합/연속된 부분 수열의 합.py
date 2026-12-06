# 오름차순으로 정렬된 수열이 주어짐.
# k : 부분 수열의 합
# 합이 k인 부분 수열이 여러 개인 경우 길이가 짧은 수열을 찾음. 
# 길이가 짧은 게 여러 개인 경우 앞쪽에 나오는 수열 
# 부분 수열의 시작 인덱스와 마지막 인덱스를 배열에 담아 출력 

def solution(sequence, k):
    l = 0
    r = 0
    answer = [l, r]
    n = len(sequence)
    min_len = n + 1
    sum_s = sequence[0]
    
    while r < n:
        if sum_s < k:
            if r == n - 1:
                break
            r += 1
            sum_s += sequence[r]
        elif sum_s > k:
            sum_s -= sequence[l]
            l += 1
        else:
            if min_len > (r-l+1):
                min_len = r-l+1
                answer = [l, r]
                
            sum_s -= sequence[l]
            l += 1
    
    return answer