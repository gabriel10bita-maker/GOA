# 8) მომხმარებელს შემოატანინე ასაკი - int და ჰკითხე, აქვს თუ არა წევრობის ბარათი - yes ან no. თუ ასაკი 0-ზე ნაკლებია, დაბეჭდე "Invalid age". თუ ასაკი 18 ან მეტია და აქვს წევრობის ბარათი, დაბეჭდე "Welcome! You get a discount.". თუ ასაკი 18 ან მეტია, მაგრამ ბარათი არ აქვს, დაბეჭდე "Welcome!". თუ ასაკი 18-ზე ნაკლებია და აქვს ბარათი, დაბეჭდე "Entry allowed with membership.". სხვა შემთხვევაში დაბეჭდე "Entry not allowed.".
age=int(input("enter age"))
famly_card=input("famly card?")
if age<0:
    print("ivalid age")
elif famly_card=="yes" and age>=18:
    print("welcome! You get a discount")
elif age>=18 and famly_card=="no":
    print("welcome")
elif famly_card=="yes" and age<=18:
    print("entery allowed with membership")
else:
    print("entery allowed")