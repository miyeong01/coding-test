# 어떤 작업 요청이 들어왔을 때 작업의 번호, 작업의 요청 시각, 작업의 소요 시간을 저장해두는 대기 큐가 있음.
# 하드디스크가 작업을 하지 않고 대기 큐가 비어있지 않다면 가장 우선순위가 높은 작업을 대기 큐에서 꺼내서 하드디스크에 그 작업을 시킴.
# 이때, 작업의 소요시간이 짧은 것, 작업의 요청 시각이 빠른 것, 작업의 번호가 작은 것 순으로 우선순위가 높음.
# 하드디스크는 작업을 한 번 시작하면 작업을 마칠 때까지 그 작업만 수행 
# 하드디스크가 어떤 작업을 마치는 시점과 다른 작업 요청이 들어오는 시점이 겹친다면 하드디스크가 작업을 마치자마자 디스크 컨트롤러는 요청이 들어온 작업을 대기 큐에 저장한 뒤 우선순위가 높은 작업을 대기 큐에서 꺼내서 하드디스크에 그 작업을 시킴.
# 하드디스크가 어떤 작업을 마치는 시점에 다른 작업이 들어오지 않더라도 그 작업을 마치자마자 또 다른 작업을 시작할 수 있음.
# jobs : 각 작업에 대해 [작업이 요청되는 시점, 작업의 소요시간]을 담은 2차원 정수 배열
# 우선순위 디스크 컨트롤러가 이 작업을 처리했을 때 모든 요청 작업의 반환 시간의 평균의 정수부분 출력 
# 반환 시간 : 작업 요청부터 종료까지 걸린 시간 

import heapq 

def solution(jobs):
    jobs.sort()
    
    current_time = 0 # 현재 시각
    heap = [] # 대기열
    i = 0 # 아직 대기열에 넣지 않은 인덱스
    total = 0 # 모든 작업의 반환 시간 합계
    count = 0 # 처리 완료한 작업의 개수
    
    while count < len(jobs):
        while i < len(jobs) and jobs[i][0] <= current_time:
            heapq.heappush(heap, (jobs[i][1], jobs[i][0]))
            i += 1
        
        if not heap:
            current_time = jobs[i][0]
        else:
            duration, request = heapq.heappop(heap)
            current_time += duration 

            total += current_time - request
            count += 1
            
    return total // len(jobs)