# Leo는 모든 음식의 스코빌 지수를 K 이상으로 만들고 싶음.
# 섞은 음식의 스코빌 지수 = 가장 맵지 않은 음식의 스코빌 지수 + (두 번째로 맵지 않은 음식의 스코빌 지수) * 2
# 모든 음식의 스코빌 지수가 K 이상이 될 때까지 반복하여 섞음.
# 모든 음식의 스코빌 지수를 K 이상으로 만들기 위해 섞어야 하는 최소 횟수 출력
# 모든 음식의 스코빌 지수를 K 이상으로 만들 수 없는 경우에는 -1 출력

import heapq

def solution(scoville, K):
    answer = 0
    heapq.heapify(scoville)
    
    while scoville[0] < K:
        if len(scoville) < 2:
            return -1
        else:
            first = heapq.heappop(scoville)
            second = heapq.heappop(scoville)

            blend = first + (second * 2)
            heapq.heappush(scoville, blend)
            answer += 1
    
    return answer
   