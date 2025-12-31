n=int(input())
lst=list(map(int,input().split()))
n=len(lst)
for i in range(n-1):
    swapped=False
    for j in range(n-1-i):
        if lst[j]>lst[j+1]:
            lst[j],lst[j+1]=lst[j+1],lst[j]
            swapped=True
    if swapped==False:
        break
print(*lst)