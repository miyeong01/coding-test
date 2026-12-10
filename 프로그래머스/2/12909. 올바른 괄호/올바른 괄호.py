# '('로 열렸으면 반드시 ')'로 닫혀야 함.
# s가 올바른 괄호이면 true, 올바르지 않은 괄호이면 false

def solution(s):
    stack = []
    
    for p in s:
        if p == '(':
            stack.append(p)
        else:
            if stack:
                if stack[-1] == '(':
                    stack.pop()
                else:
                    return False
            else:
                return False        
            
    if stack:
        return False
    else:
        return True