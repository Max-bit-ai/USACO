a=list(map(int,input().split()))
new1=[]
new2=[]

for i in a:
    if i<0:
        new1.append(i)
#        a.remove(i)
#        print(i)
#        print(new)
for i in a :
    if i>=0:
        new2.append(i)
        
print(new1)
print(new2)
new1.extend(new2)
print(new1)