# 6) მომხმარებელს შემოაყვანინე: ანგარიშზე არსებული თანხა, და თანხა, რომლის გამოტანაც სურს. თუ გამოსატანი თანხა ანგარიშზე არსებულ თანხაზე მეტია, დაბეჭდე "Insufficient balance". სხვა შემთხვევაში, შეამოწმე, არის თუ არა გამოსატანი თანხა 0-ზე მეტი. თუ კი, დაბეჭდე დარჩენილი თანხა; თუ არა, დაბეჭდე "Invalid amount".
have=input("enter what you have")
want=input("enter what you want")
if have>want:
    print("Insufficient balance")
elif want>0:
    print(have-want)
else:
    print("Invalid amount")