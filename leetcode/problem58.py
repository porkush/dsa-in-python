s = "hello world  "
count=0
for i in range(len(s)-1, -1, -1):
    if s[i] == " ":
        if count > 0:
            break   # means last word ended
    else:
        count += 1
print(count)
