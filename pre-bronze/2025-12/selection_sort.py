n=int(input())
lst=list(map(int,input().split()))
n=len(lst)

for i in range(n-1):
    min_pos=i
    for j in range(i+1,n):
        if lst[j]<lst[min_pos]:
            min_pos=j
    lst[i],lst[min_pos]=lst[min_pos],lst[i]
print(*lst)