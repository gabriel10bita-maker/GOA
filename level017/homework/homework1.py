# 1) მომხმარებელს შემოაყვანინე რიცხვი. თუ რიცხვი დადებითია, დაბეჭდე "Positive". თუ უარყოფითია, დაბეჭდე "Negative". თუ ნულია, დაბეჭდე "Zero".
num=int(input("enter num"))
if num>0:
    print("positive")
    if not num>0:
        print("negetive")
    elif num<=0:
        print("zero")