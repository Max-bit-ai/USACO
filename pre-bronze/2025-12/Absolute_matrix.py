n,m=map(int,input().split())
mtrx=[]
for i in range(n):
    mtrx.append(list(map(int,input().split())))
for i in range(n):
    for j in range(m):
        print(abs(mtrx[i][j]),end=' ')
    print()