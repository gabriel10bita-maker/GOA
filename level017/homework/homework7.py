# 7) პროგრამას წინასწარ განუსაზღვრე სწორი მომხმარებლის სახელი და პაროლი. correct_username = "admin"  correct_password = "12345" მომხმარებელს შემოაყვანინე ორივე. თუ მომხმარებლის სახელი სწორია, შეამოწმე პაროლი. თუ პაროლიც სწორია, დაბეჭდე "Welcome!"; თუ არასწორია, დაბეჭდე "Wrong password". თუ მომხმარებლის სახელი არასწორია, დაბეჭდე "Wrong username"
name=input("enter name")
passowrd=input("enter name")
correct_username="admin"
corect_password="12345"
if name==correct_username:
    if passowrd==corect_password:
        print("welcome")
    elif passowrd!=corect_password:
        print("wrong password")
    elif name!=correct_username:
        print("wrong username")