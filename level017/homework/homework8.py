#8) მომხმარებელს შემოაყვანინე მთელი რიცხვი. თუ რიცხვი დადებითია: შეამოწმე, ლუწია თუ კენტი. თუ ლუწია, დაბეჭდე "Positive Even"; თუ კენტია, დაბეჭდე "Positive Odd". თუ რიცხვი უარყოფითია: შეამოწმე, ლუწია თუ კენტი - დაბეჭდე "Negative Even" ან "Negative Odd". თუ ნულია, დაბეჭდე "Zero".
num=int(input("enter num"))
if num>0:
    if num%2==0:
        print("positive even")
    elif num%2==1:
        print("positive odd")
if num%2==0:
   if num>0:
        print("negative even")
if num%2==1:
    if num>0:
        print("negetive odd")
