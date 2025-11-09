str= input("enter the words").split()
prefix= str[0]
for i in str[1:]:
    while not i.startswith(prefix):
        prefix= prefix[:-1]
        if not prefix:
            print(" empty")
            break
print(prefix)