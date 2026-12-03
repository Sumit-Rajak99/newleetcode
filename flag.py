n=[1,2,3,4,5,6,3]
j=int(input("enter any number: "))

f=False

for i in n:
    if i==j:
        print("exit")
        f=True
if f==False:
    print("not exit")        