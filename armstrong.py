n=int(input("enter a number: "))
length=len(str(n))
temp=n
sum=0
while(temp>0):
    last=temp%10
    sum+=last**length
    temp=temp//10
if(sum==n):
    print("armstrong")
else:
    print("not armstrong")