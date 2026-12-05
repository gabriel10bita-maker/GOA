# 4) მომხმარებელს შემოაყვანინე ტემპერატურა ცელსიუსში. 30-ზე მეტი — "Very Hot";  20-30 — "Warm";  10-19 — "Cool";  0-9 — "Cold";  0-ზე ნაკლები — "Freezing".
# ნაწილი 2 — Nested If - ჩაშენებული If-ები
temp=int(input("enter temp"))
if temp>30:
    print("very hot")
    if temp>20 and temp<30:
        print("warm")
    elif temp>10 and temp<19:
        print("cool")
    elif temp>0 and temp<9:
        print("cold")
    elif temp<0:
        print("freezing")