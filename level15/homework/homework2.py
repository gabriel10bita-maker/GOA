#2) მომხმარებელს შემოატანინე მთელი რიცხვი - int. თუ რიცხვი დადებითია, დაბეჭდე "Positive". თუ რიცხვი უარყოფითია, დაბეჭდე "Negative". სხვა შემთხვევაში დაბეჭდე "Zero"
num = int(input('enter any num: '))

if num > 0:
    print('positive')
elif num < 0:
    print("negative")
else:
    print("zero")