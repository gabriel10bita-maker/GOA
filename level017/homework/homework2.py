# 2) მომხმარებელს შემოაყვანინე გამოცდის ქულა (0-100).  90-100 — "Excellent";  70-89 — "Good";  50-69 — "Average";  0-49 — "Failed".
score=int("enter points")
if score>90 and score>100:
    print("exselent")
elif score<70 and score>89:
    print("good")
elif score>50 and 69>score:
    print("avarege")
elif score>0 and score<49:
    print("failed")