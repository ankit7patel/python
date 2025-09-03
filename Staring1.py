#string
#sequence
#ordered
#immutable just like tuple
#collection of charaters
#a-z, A-Z, 0-9, !@#$%^&*

'''s="apple is good for health"

print(s[13:17]) #for


#upper(), lower(),
#isalpha(), isdigit(), isupper(), islower(),-->boolean output.

s="apple"
s1="9349119"

print(s.upper())
print(s.lower())
print("==============")
print(s.isalpha()) #all element must be alphabet
print(s.isdigit())#all element must be  digit
print("=============")
s2="APPLE IS GOOD FOR HEALTH"
print(s2.isupper())  #true cheak all  alphabet


 Q1-          WAP to count number of alphabet ,digits ,specail_character
             WAP letter , lower letter in string in a string s

            s="india is GREAT !!! 12345"

'''
#split(), join(), string manipulate
#string split("substring")--> return list

s="python in very helpful in ML"

a=s.split("in")
print(a)

#print("we " + " are " + "1") #concatenate

#"".join(interable)

lis=['python' , 'is' , 'very' , 'helpful']
a= " ".join(lis)
print(a)
b=" @ ".join(lis)
print(b)
























