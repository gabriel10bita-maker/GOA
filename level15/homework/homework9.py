# 9) მომხმარებელს შემოატანინე ინტერნეტის მოხმარების რაოდენობა - float GB-ებში და ჰკითხე, არის თუ არა მომხმარებელი ახალი აბონენტი - yes/ ან no. თუ მოხმარება 0-ზე ნაკლებია, დაბეჭდე "Invalid usage". თუ მოხმარება 100 GB-ზე მეტია, დაბეჭდე "Unlimited package recommended". თუ მოხმარება 50-დან 100 GB-მდეა და მომხმარებელი ახალი აბონენტია, დაბეჭდე "50% discount on your package". თუ მოხმარება 50-დან 100 GB-მდეა, დაბეჭდე "Standard package recommended". სხვა შემთხვევაში დაბეჭდე "Basic package recommended".
use=float(input("enter GB"))
subscriber=input("are you a subscriber")
if use<0:
    print("ivalid usage")
elif use>100:
    print("Unlimited package recomended")
elif use>50 and use<100 and subscriber=="yes":
    print("50% discount on your package")
elif  use>50 and use<100:
    print("standart package recomended")
else:
    print("basik package recomanded")
