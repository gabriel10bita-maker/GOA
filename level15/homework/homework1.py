# 1) მომხმარებელს შემოატანინე ასაკი - age. თუ ასაკი 0-ზე ნაკლებია, დაბეჭდე "Invalid age". თუ ასაკი 18 ან მეტია, დაბეჭდე "Adult". სხვა შემთხვევაში დაბეჭდე "Minor".
age = int(input('enter your age: '))

if age < 0:
    print('invalid age')
elif age > 18:
    print('adult')
else:
    print('minor')