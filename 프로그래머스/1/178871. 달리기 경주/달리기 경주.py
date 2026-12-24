def solution(players, callings):
    answer = [""]* len(players)
    p = {} # 키 : 선수이름, 값 : 인덱스
    
    for i, name in enumerate(players): 
        p[name] = i
        
    
    for name in callings:
        cur_idx = p[name] # 불린 사람의 현재 인덱스 번호 
        front_name = players[cur_idx-1]
                       
        # players 배열에서 이름 순서 변경해주기
        players[cur_idx-1] = players[cur_idx]
        players[cur_idx] = front_name
        
        
        # 딕셔너리에 위치 바꾸기
        p[name] = cur_idx - 1
        p[front_name] = cur_idx
                
    
    
    return players