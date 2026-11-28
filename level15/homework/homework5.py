# 5) მომხმარებელს შემოატანინე ნივთის ფასი - float და ჰკითხე, არის თუ არა სტუდენტი - yes ან no. თუ ფასი 0-ზე ნაკლებია ან 0-ის ტოლია, დაბეჭდე "Invalid price". თუ მომხმარებელი სტუდენტია - yes, და ფასი 100 ლარზე მეტია, დაბეჭდე "20% discount". თუ მომხმარებელი სტუდენტია, დაბეჭდე "10% discount". სხვა შემთხვევაში დაბეჭდე "No discount".
price = float(input('enter the items price: '))
quest = input('are you a student: ')
if price <= 0:
    print('invalid price...')
elif quest == 'yes' and price > 100:
    print('20% discount')
elif quest == 'yes':
    print('10% discount')
else:
    print('no discount')