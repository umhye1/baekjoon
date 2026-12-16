def solution(n, k, enemy):
    answer = 0
    left = 0
    right = len(enemy)
    
    
    def check(mid): # 해당 라운드 수만큼 막을 수 있는지 검사
        e = enemy[:mid] 
        e.sort(reverse=True)

        # 무적권을 다 사용해도 막을 수 없는 경우
        if sum(e[k:]) > n :
            return False
        
        # 무적권 사용해서 막을 수 있는 경우
        return True
    
    
    while left <= right :
        mid = (left + right) // 2
        
        if check(mid) :
            answer = mid
            left = mid + 1
        
        else:
            right = mid - 1
    
    return answer