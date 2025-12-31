import random
number = []
b=random.randint(0,200)
for i in range (b):
    rn=random.randint(-200,200)
    number.append(rn)
a=number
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
        

new1.extend(new2)
print(new1)