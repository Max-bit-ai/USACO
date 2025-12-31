n,m=map(int,input().split())
mtrx=[]
for i in range(n):
    mtrx.append(list(map(int,input().split())))
for i in range(m):
    for j in range(n):
        print(abs(mtrx[j][i]),end=' ')
    print()