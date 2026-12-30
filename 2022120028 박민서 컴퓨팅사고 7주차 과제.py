import random

x = int(input("시작하려면 500원을 투입하세요:"))
if x == 500:
    hit = 0
    homerun = 0
    
    for i in range(1, 6):
        ball = random.randint(1,9)
        swing = int(input(f"{i}회 스윙 위치(1~9)를 입력하세요:"))
        print ("투구 위치는", ball ,"이다, 스윙 위치는", swing ,"이다.")
        if ball - swing == -1 or ball - swing == 1:
            print("안타")
            hit = hit + 1
        elif ball-swing == 0:
            print("홈런")
            homerun = homerun + 1
        else:
            print("헛스윙")
            
    print("게임 종료 안타 개수는 ",hit,"이다, 홈런 개수는 ",homerun, "이다.")       
        
elif x != 500:
    print("500원을 입력하시오.")