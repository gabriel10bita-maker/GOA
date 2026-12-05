# 3) მომხმარებელს შეეკითხეთ ასევე დღე როდის სურს ბილეთის დაჯავშნა და თუ ესდღე არის კვირა და თუ არის 18 წლიდან 29 წლამდე მას ეკუთვნის 30% ფასდაკლებას, თქვენ უნდა დაბეჭდოთ რა იქნება ბილეთის ფასი ფასდკალების შემდეგ
day=input("enter a day")
age=int(input("enter age"))
price=int(input("enter price"))
if day=="sunday" and age>18 and age<29:
    print("30% off")
    a=(price*30)/100
    print(price-a)