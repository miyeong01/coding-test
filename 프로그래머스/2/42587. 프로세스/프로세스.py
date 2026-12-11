# 실행 대기 큐에서 대기중인 프로세스 하나를 꺼냄.
# 큐에 대기중인 프로세스 중 우선순위가 더 높은 프로세스가 있다면 방금 꺼낸 프로세스를 다시 큐에 넣음.
# 만약 그런 프로세스가 없다면 방금 꺼낸 프로세스 실행
# 한 번 실행한 프로세스는 다시 큐에 넣지 않고 그대로 종료
# priorties : 현재 실행 대기 큐에 있는 프로세스의 중요돠 순서대로 담긴 배열
# location : 몇 번째로 실행되는지 알고싶은 프로세스의 위치
# 해당 프로세스가 몇 번째로 실행되는지 출력 

def solution(priorities, location):
    count = 0
    q = list(enumerate(priorities))
    while q:
        m = max(p for i, p in q)
        index, priority = q.pop(0)
        
        if priority < m:
            q.append((index, priority))
        else:
            count += 1
            if index == location:
                return count