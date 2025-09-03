for i in range(100,9001):
    sum=0
    lenth=len(str(i))
    temp=i 
    while(i>0):
        last=i%10
        sum+=last**lenth
        i=i//10
    if(temp==sum):
        print(sum)