import random
num=random.randint(1,100)
n=0
while n != num:
    n=int(input('guess the number :'))
    if n>num:
        print('smaller')
    elif n<num:
        print('bigger')
print('correct')