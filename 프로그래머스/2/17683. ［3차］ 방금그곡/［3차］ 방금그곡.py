sheet = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

def solution(m, musicinfos): # 시작 시간, 끝난 시간, 음악 제목, 악보 정보
    answer = "(None)" # 음악 제목
    max_time = 0 # 재생된 시간 max값
    
    
    # m도 바꾸기
    m = m.replace("C#","가")
    m = m.replace("D#","나")
    m = m.replace("F#","다")
    m = m.replace("G#","라")
    m = m.replace("A#","마")
    print(m)
    
    for i in range(len(musicinfos)):
        start, finish, title, sheet_info = musicinfos[i].split(",")
        
        
        # C#->가, D#-> 나,F# -> 다,G#->라 , A# -> 마
        sheet_info = sheet_info.replace("C#","가")
        sheet_info = sheet_info.replace("D#","나")
        sheet_info = sheet_info.replace("F#","다")
        sheet_info = sheet_info.replace("G#","라")
        sheet_info = sheet_info.replace("A#","마")
        print(sheet_info)
        
        sharp_count = sheet_info.count("#") # #의 개수 count
        music_time = len(sheet_info) - sharp_count 
        
        
        # 시간 계산 (굳이해야함?)
        sh,sm = map(int, start.split(":"))
        start_time = sh*60 + sm
        fh,fm = map(int, finish.split(":"))
        finish_time = fh*60 + fm
        
        time = finish_time - start_time 
        
        # 음악 길이보다 재생된 시간이 길 때 : 음악이 끊김없이 처음부터 반복
        if time > music_time :
            a = time // music_time 
            b = time % music_time
            
            sheet = sheet_info * a + sheet_info[:b]
        
        else: 
            sheet = sheet_info[:time]
        
        if m in sheet:
            # 조건이 일치하는 음악이 여러 개인 경우
            # 라디오에서 재생된 시간이 제일 긴 음악 제목을 반환 
            # 재생된 시간도 같을 경우 먼저 입력된 음악 제목을 반환한다.
            if time > max_time:
                answer = title
                max_time = time
    
    return answer