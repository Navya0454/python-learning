#simple prog
print("Hello,World!")
#print single value
print(20)
print(10+20)
#print multiple values
name="Navya"
age=20
print(name,age)
#sep parameter
print(10,20,sep="-")
#end parameter
print("Hello",end="")
print("World")
#file parameter
print("hello",file=open("output.txt","w"))
#flush parameter
print("Hello",flush=True)
#statements
#1-assignment
x=20
print(x)
#2-expression
x=10
y=20
print(x+y)
#3-conditional
if 100>50:
    print("True")
#4-Looping
for i in range(4):
    print(i)
#5-import
import math
print(math.sqrt(10))
#6-return
def add(a,b):
    return a+b
#7-break
for i in range(20):
    if i==15:
        break
    print(i)
#8-continue
for i in range(10):
    if i==5:
        continue
    print(i)
#9-pass
pass