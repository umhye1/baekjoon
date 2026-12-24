def solution(tickets):
    
    def dfs(start):
        if len(tickets) + 1 == len(answer):
            return True
        
        for i in range(len(tickets)):
            if tickets[i][0] == start and visited[i] == False: # 출발지가 현재 공항인 경우
                
                # 성공
                visited[i] = True # 방문처리
                answer.append(tickets[i][1])
                if dfs(tickets[i][1]):
                    return True
                
                
                # 실패 - 되돌리기
                visited[i] = False
                answer.pop()
                
    
    answer = ["ICN"]
    visited = [False] * len(tickets)
    tickets.sort()
    dfs("ICN")
        
        
    return answer