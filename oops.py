#Create a class and object, through the object how we can access the methods
class test:   #create a class
    def myfunc(self):   #self represents a class
        pass
    def myfunc2(self):
        print("Leo")

myobj = test() #create an object for the class
myobj.myfunc() #through the object we can access the methods
myobj.myfunc2()

#Example 2
class testclass:
    def myfunc3(self, name):
        print(name)
myobj1 = testclass()
myobj1.myfunc3("Henry")

#Example 3
class testclass2:
    def myfunc4(self):
        print("hello")
    @staticmethod       #we can directly call using class
    def myfunc5(self,num):
        print(self, num)

myobj2 = testclass2()
myobj2.myfunc4()
myobj2.myfunc5(100,200)
testclass2.myfunc5(15,30)

#3 types of variables
#Global Variables
#class variables
#Local Variables

#Example 4
class testclass3:
    a,b=10,20   #class variables
    def myfunc6(self):  #method
        print(self.a+self.b)
    def myfunc7(self):
        print(self.a*self.b)
myobj3 = testclass3()  #created object
myobj3.myfunc6() #using object we are calling the method
myobj3.myfunc7()

#Example 5
i,j = 1,2 #Global variables

class testclass4: # creating class
    c,d=20,40  #class variable
    def myfunc8(self,x,y): #x,y are local variables
        print(x,y)  #x,y are local variables
        print(self.c,self.d) #c,d are class variables
        print(i,j) #i,j are global variables

myobj4 = testclass4() #creating object
myobj4.myfunc8(1000,2000) #using object we can call the method

#Example 5
k,l = 15,15 #Global variable

class testclass5:  #creating class
    k,l = 12,12 # class variable
    def myfunc9(self,k,l):
        print(self.k+self.l) #class variable
        print(k+l) #local variables
        print(globals()['k']+globals()['l'])  #global variables

myobj5 = testclass5()
myobj5.myfunc9(9,9)

#create class using multiple objects
class testclass6:
    def myfunc10(self,displaymessage):
        print("One class can have multiple objects")
        print(displaymessage)
myobj6 = testclass6()
myobj6.myfunc10("one object")
myobj7 = testclass6()
myobj7.myfunc10("2nd object")


#Constructor
class testclass7:
    def __init__(self):  #creating constructor and it has fixed name
        print("this is constructor")
    def myfunc11(self,x,y): #creating method
                  return(x+y)
mc = testclass7() #invoke constructor automatically
#mc.myfunc11() #method we have call explicitely by using object
print(mc.myfunc11(10,20))

#Constructor expecting an argument
class testclass8:
    name='Harry'  #class variable
    def __init__(self,name): #constructor expecting one argument
        print(name) #local variable
        print(self.name) #class variable
myobj8 = testclass8("Jenny") #passing parameter to the constructor

#Req is: create one class using Emp, inside class we have constructor having 3 argumnets eid,ename,sal and also it contains a method called display() which will print
#eid,ename & sal

class Emp: #create class
    def __init__(self,eid,ename,sal):
        self.eid=eid #stored them in a class variable
        self.ename=ename
        self.sal=sal
    def display(self):
        print(self.eid,self.ename,self.sal)

myobj9 = Emp(10,"Prem",42)
myobj9.display()


















