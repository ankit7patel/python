# for i in range(10):
#     print(i)
#     if i==5:
#         break

# for i in "python":
#     print(i,end="")
#     if i=='o':
#         break

v="AEIOUaeiou"
s="apple is 'good' for health"
for i in s:
    if i in v:
        continue
    print(i,end="")