import random
number = []
a=int(input())
for i in range (a):
    rn=random.randint(-10,10)
    number.append(rn)
new1=[]
new2=[]

for i in number:
    if i<0:
        new1.append(i)
#        a.remove(i)
#        print(i)
#        print(new)
for i in number :
    if i>=0:
        new2.append(i)
        

new1.extend(new2)
print(new1)
