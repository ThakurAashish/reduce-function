from functools import reduce 

num =[1,2,4,6,8,10]

def mysum(x,y):
    return x+y

sum = reduce (mysum, num)
print(sum)