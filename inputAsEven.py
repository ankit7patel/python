limit=int(input("enter limit: "))
i=0
sum=0
while(i<limit):
    num=int(input("enter number: "))
    if(num%2==0):
        sum+=num
        i=i+1
print("total even number sum is: ",sum)
    
