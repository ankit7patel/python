num=int(input("Enter a number: "))
product=1
while(num>0):
		last=num%10
		product=(last*product)
		num=num//10
print(product)