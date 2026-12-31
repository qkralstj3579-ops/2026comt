def sumbit_assignment(on_time, late_min, has_comment, penalty):
    score = 100
    
    if on_time == False:
        if late_min <=10:
            score = score - 5
        elif late_min <= 30:
            score = score - 20
        elif late_min <= 60:
            score = score - 30
        else :
            score = score - 50
    if has_comment == False:
        score = score - 10
    
    if penalty > 10:
        penalty = 10
    elif penalty <0:
        penalty = 0
    
    score = score - penalty
    
    if score >= 90:
        print("A")
    elif score >= 80:
        print("B")
    elif score >= 70:
        print("C")
    elif score >= 60:
        print("D")
    else:
        print("F")
        
sumbit_assignment(True, 0, True, 8)
sumbit_assignment(False, 10, True, 6)
sumbit_assignment(False, 25, False, 5)
sumbit_assignment(False, 50, False, 5)
sumbit_assignment(False, 90, False, 10)     
        
        