m=int(input('input a number -> '))
n=2*m+1
for i in range(n):
    for j in range(n):
        if i==j or i+j == n-1:
            print("|",end=' ')#delete space if u want | change anything u want| this is x
        else:
            print("-",end=' ')#also for this|this is the space around x
    print()
    
# 