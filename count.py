limit=int(input("enter a limit: "))
n=0
pos=0
neg=0
zero=0
for i in range(1,limit+1):
    n=int(input("Enter a number: "))
    if(n<0):
        neg+=1
    elif(n>0):
        pos+=1
    elif(n==0):
        zero+=1
print("no of negatives: ",neg)
print("no of positive: ",pos)
print("no of zeros: ",zero)
