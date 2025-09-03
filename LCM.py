

num1=int(input("enter 1st number:")) #36
num2=int(input("enter 2st number:")) #24
factor=0

if num1>num2:
    s=num2
else:
    s=num1

for i in range(s,1,-1): # 24 to 2 (-1)--> 24,23,22,.....2
    if num1%i==0 and num2%i==0: #36%24==0 and 24%24==0
        print("HCf",i)          #36%23==0 and 24%23==0
        factor=1
        break
if factor==0:
    print("no factor is possible")


