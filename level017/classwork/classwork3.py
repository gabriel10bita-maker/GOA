age=int(input("enter age"))
points=int(input("enter points"))
if age>=18:
    if points>=90:
        print("excelent")
    elif points>=70:
        print("good")
    else:
        print("faild")
elif age<18:
    if points>=80:
        print("very good")
    elif points>=50:
        print("passed")
    else:
        print("failed")