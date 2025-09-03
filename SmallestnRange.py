limit=int(input("Enter a limit: "))
n=int(input("enter number: "))
smallest=n
for i in range(2,limit+1):
    n=int(input("enter number: "))
    if(n<smallest):
        smallest=n
print(smallest)