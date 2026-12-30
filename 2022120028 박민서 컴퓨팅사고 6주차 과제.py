import random
age = int(input("나이를 입력하시오:"))

if age >= 16:
    print("야간 대여 가능")
    coin = random.choice(['앞','뒤'])
    if coin == '앞':
        print ("당첨. 대여료 무료")
    else:
        print("꽝 , 1000원")
    
elif age >= 10 :
    isP = input("부모님과 같이 왔는지:")
    if isP =='예':
        print("야간 대여 가능")
        coin = random.choice(['앞','뒤'])
        if coin == '앞':
            print ("당첨. 대여료 무료")
        else :
            print("꽝 , 1000원")
else :
    print("야간 대여 불가능")
    
    
    
