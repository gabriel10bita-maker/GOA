# 7) მომხმარებელს შემოატანინე გამოცდის ქულა - int. თუ ქულა 0-ზე ნაკლებია ან 100-ზე მეტია, დაბეჭდე "Invalid score". თუ ქულა 90 ან მეტია, დაბეჭდე "Excellent". თუ ქულა 70-დან 89-მდეა, დაბეჭდე "Good". თუ ქულა 50-დან 69-მდეა, დაბეჭდე "Passed". სხვა შემთხვევაში დაბეჭდე "Failed".
points=int(input("enter your name"))
if points<0 or 100<points:
    print("invalid score")
elif points>70 and 89>points:
    print("Good")
elif 90<points:
    print("excelent")
elif points<69 and 50<points:
    print("passed")
else:
    print("faild")