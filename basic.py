ch=input("enter a character, single digit, consonent, special character: ")
v="AEIOUaeiou"
if ch in v:
    print("vowels")
elif ch>='A' and ch<="Z" or ch>='a' and ch<='z':
    print("consonent")
elif ch>='0' and ch<='9':
    print("number")
else:
    print("special character")