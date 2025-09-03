for i in range(100,9001):
    n=i
    sum=0
    while(n>0):
        rev=n%10
        sum=(sum*10)+rev
        n=n//10
    if(sum==i):
        print(sum)