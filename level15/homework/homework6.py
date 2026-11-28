# 6) მომხმარებელს შემოატანინე ხელფასი - float და სამუშაო გამოცდილება წლების მიხედვით - int. თუ ხელფასი 0-ზე ნაკლებია ან 0-ის ტოლია, დაბეჭდე "Invalid salary". თუ გამოცდილება 5 წელზე მეტია, დაბეჭდე "Salary increased by 20%". თუ გამოცდილება 2-დან 5 წლამდეა, დაბეჭდე "Salary increased by 10%". სხვა შემთხვევაში დაბეჭდე "No salary increase"
payment = int(input('enter your monthly payment: '))
expirience = int(input('years of expirience: '))
if 0 >= payment:
    print('invalid payment!')
elif expirience > 5:
    print('20% salary increase!')
elif 2 < expirience < 5:
    print('10% salary increase.')
else:
    print('no salary increase')