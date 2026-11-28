# 3) მომხმარებელს შემოატანინე ტემპერატურა - float. თუ ტემპერატურა 0-ზე ნაკლებია, დაბეჭდე "Freezing". თუ ტემპერატურა 0-დან 25-მდეა, დაბეჭდე "Normal". თუ ტემპერატურა 25-ზე მეტია, დაბეჭდე "Hot".
temp = float(input('enter the temperature outside: '))

if temp < 0:
    print("freezing")
elif 0 < temp < 25:
    print('normal')
else:
    print('hot')