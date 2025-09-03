print("choose 1 for temp in celsius")
print("choose 1 for temp in farehfaheit")
ch=int(input("Enter your choice: "))
if ch==1:
    f=float(input("Enter temp in fah: "))
    c=(f-32)/1.8
    print("temp in celsius is: {:.2f}".format(c))
elif ch==2:
    c=float(input("Enter temp in cel: "))
    f=(1.8*c)+32
    print("temp in fah is: {:.2f}".format(f))
else:
    print("Invalid choice")