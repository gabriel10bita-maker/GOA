num=int(input("enter num"))
if num%2==0:
    print("positive number")
elif num%2==1 and num>0:
    print("positive odd num")
elif num%2==1 and num<0:
    print("negitive num")
elif num<0:
    print("negitive num")