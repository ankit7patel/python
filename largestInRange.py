limit=int(input("Enter a limit: "))
largest=0
for i in range(1,limit+1):
    n=int(input("enter number: "))
    if(n>largest):
        largest=n
print(largest)