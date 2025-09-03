limit=int(input("Enter limit: "))
even_sum=0
odd_sum=0
for i in range(1,limit+1):
    n=int(input("Enter number: "))
    if(n%2==0):
        even_sum+=n
    elif(n%2!=0):
        odd_sum+=n
print("sum of even is: ",even_sum)
print("odd of even is: ",odd_sum)
    