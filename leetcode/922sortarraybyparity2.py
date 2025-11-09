i,j=0,1
a=list(map(int,input("enter the numbers ").split()))
n=len(a)
while i<n and j<n:
    if a[i]%2==0:
        i+=2
    elif a[j]%2==1:
        j+=2
    else:
        a[i],a[j]=a[j],a[i]
        i+=2
        j+=2
print(a)