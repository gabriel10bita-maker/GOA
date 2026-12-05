# 5) მომხმარებელს შემოაყვანინე ასაკი და აქვს თუ არა ბილეთი - yes ან no. თუ ასაკი 18 ან მეტია: გამოითვალე, თუ ბილეთი აქვს, შეუძლია შესვლა; თუ ბილეთი არ აქვს, ვერ შევა. და თუ ასაკი 18-ზე ნაკლებია, დაბეჭდე "You are too young"
age=int(input("enter age"))
card=(input("do you have card"))
if age>=18 and card=="yes":
    print("enter")
elif age>=18 and card=="no":
    print("can not enter")
elif age<=18:
    print("you are to young")