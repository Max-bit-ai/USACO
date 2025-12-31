def s_m(a,b):
    n=len(a)
    for i in range(n):
        for j in range(n):
            print(a[i][j]+b[i][j],end=' ')
        print()
n=int(input())
m1=[list(map(int,input().split())) for i in range(n)]
m2=[list(map(int,input().split())) for i in range(n)]
s_m(m1,m2)