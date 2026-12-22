# I 숫자 : 큐에 주어진 숫자 삽입
# D 1 : 큐에서 최댓값 삭제
# D -1 : 큐에서 최솟값 삭제
# operations : 이중 우선순위 큐가 할 연산
# 모든 연산을 처리한 후 큐가 비어있으면 [0, 0] 비어있지 않으면 [최댓값, 최솟값] 출력 

import heapq

def solution(operations):
    heap = []
    
    for operation in operations:
        command, number = operation.split(" ")
        if command == "I":
            heapq.heappush(heap, int(number))
        else:
            if heap:
                if number == "1":
                    heap.remove(max(heap))
                else:
                    heapq.heappop(heap)
            else:
                continue
    
    if heap:
        return [max(heap), heap[0]]
    else:
        return [0, 0]