m1=float(input("enter the test marks 1:"))
m2=float(input("enter the test marks 2:"))
m3=float(input("enter the test marks 3:"))

marks=[m1,m2,m3]
marks.remove(min(marks))
best_two_average=sum(marks)/2
print("best of two test average:",best_two_average)
