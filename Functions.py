#Functions are user defined
#we need to use def keyword to represent functions
def myfun():
    print("hello")

myfun()

def myfun1(name):     #single parameter we are using
    print("hello", name)
myfun1("Leo") #in this function we are giving the parameter value

#sum of 2 numbers using functions
def cal(a,b):
    return a+b
sum = cal(10,20)
print(sum)
print(cal(100,200))

def none():
    return
print(none()) #it will return None

def check(a,b):
    print(a+b)
check(13,17)

#Local Variables and Global variables
global_var = 2  #global_variable

def func():
    local_var = 3 #local variable
    print(local_var)
    print(global_var)
func()
print(global_var) #valid becoz global_var is global variable we can access from outside
#print(local_var) #invalid becoz local_var is local variable of fun() and we cannot access from the outside.

xy = 100; #Global Variable

def test():
    xy = 200; #Local Variable
    print(xy)

test()

#Example - we have global variable and inside the function we need to change the global variable
#Using Global Variable in Local Variable and update value
global_variable = 20

def testfun():
    global global_variable
    global_variable = 2000
    print(global_variable)

testfun()

x = 15;

def gfunc():
    global x
    x = 1500
    print(x)

gfunc()
print(x)

#global variables also we can create inside the function using global keyword
def gfunc2():
    global y
    y = 123
    print(y)

gfunc2()
print(y)

#2 types of arguments/parameters we can pass to the function
#Positional arguments
#keyword arguments

def afunc(i,j):
    print(i,j)


afunc(10,20)  #positional arguments
afunc(j=20,i=10) #keyword arguments

#Default values assigned to positional arguments
def bfunc(i,j=25):
    print(i,j)

bfunc(100,200)
bfunc(100)

#Keyword Arguments
def greetings(name,greeting):
    print(greeting+" "+name)
greetings(name='John',greeting='Hello')
greetings(greeting='Hello',name='Harry')

#combination of positional and keyword arguments
def dfunc(a,b,c):
    print(a,b,c)

dfunc(1,2,3) #positional arguments
dfunc(a=12,b=15,c=20) #keyword arguments

dfunc(15,b=23,c=14);
dfunc(19,99,c=56)

#Function can return multiple values








