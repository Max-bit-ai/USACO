n,m,q=map(int,input().split())
mtrx=[]
for i in range(n):
    mtrx.append(list(map(int,input().split())))
for i in range(q):
    a,b=map(int,input().split())
    mtrx[a-1],mtrx[b-1]=mtrx[b-1],mtrx[a-1]
for i in range(n):
    print(*mtrx[i])