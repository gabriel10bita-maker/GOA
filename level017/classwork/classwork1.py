# 1) მომხმარებელს შემოაყვანინეთ მისი სახელი და პაროლი. თუ სახელი არის admin და პაროლი არის 12345, დაბეჭდოს "Login Successful", თუ მომხმარებლის სახელი სწორია, დაბეჭდოს "Incorrect password", თუ მომხმარებლის სახელი არასწორია, დაბეჭდოს "Icorrect username".
name=input("enter name")
password=input("enter password")
if name=="admin" and password=="12345":
    print("login secssesfull")
elif name=="admin":
    print("incorect password")
elif password=="12345":
    print("icorrect username")