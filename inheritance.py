#single inheritance

# class A:
#     def m1(self):
#         print("this is a m1 method from class A")
#
# class B(A):
#     def m2(self):
#         print("this is a m2 method from class B")
#
# myobj = B()
# myobj.m1()
# myobj.m2()

#Example 2
class C:
    x,y = 1,2
    def m3(self):
        print(self.x+self.y)
class D(C):
    a,b = 5,5
    def m4(self):
        print(self.a-self.b)

myobj1 = D()
myobj1.m3()
myobj1.m4()

#multilevel inheritance
# class E:
#     c,d = 2,2
#     def m5(self):
#         print(self.c+self.d)
# class F(E):
#     e,f = 15,10
#     def m6(self):
#         print(self.e-self.f)
# class G(F):
#     i,j = 3,3
#     def m7(self):
#         print(self.i*self.j)
# myobj2 = G()
# myobj2.m5()
# myobj2.m6()
# myobj2.m7()

#Heirarchy inheritance
# class E:
#     c,d = 2,2
#     def m5(self):
#         print(self.c+self.d)
# class F(E):
#     e,f = 15,10
#     def m6(self):
#         print(self.e-self.f)
# class G(E):
#     i,j = 3,3
#     def m7(self):
#         print(self.i*self.j)
# myobj2 = F()
# myobj2.m6()
# myobj2.m5()

#multilevel inheritance
class E:
    c,d = 2,2
    def m5(self):
        print(self.c+self.d)
class F:
    e,f = 15,10
    def m6(self):
        print(self.e-self.f)
class G(E,F):
    i,j = 3,3
    def m7(self):
        print(self.i*self.j)
myobj2 = G()
myobj2.m5()
myobj2.m6()
myobj2.m7()

#calling parent class method using childclass (super())
class A:
    def m1(self):
        print("This is m1 method from class A")
class B(A):
    def m1(self):
        print("This is m1 method from class B")
        super().m1()

myobj1 = B()
myobj1.m1()

#Another Example
class X:
    m,n = 9,10

class Y(X):
    num1,num2 = 10,20 #class variables
    def m1(self,k,l): #local variables
        print(k+l) #local variables
        print(self.num1+self.num2) #class variables
        print(self.m + self.n) #class variables

myobj2 = Y()
myobj2.m1(200,400)

#Overriding variables
class Parent:
    name = 'Leo'
class child(Parent):
    name = 'Leonard'
    def test(self):
        print(super().name)

cobj = child()
print(cobj.name)
(cobj.test())

#overriding methods
class Bank:
    def rateOfInterest(self):
        return 0
class XBank(Bank):
    def rateOfInterest(self):
        return 10
class YBank(Bank):
    def rateOfInterest(self):
        return 20

objectx = XBank()
print(objectx.rateOfInterest())

#Overloading (polymorphism) - one method having different forms is called polymorphism
class Human:
    def sayHello(self,name=None):
        if name is not None:
            print("Hello" +name)
        else:
            print('Hello')

h=Human()
h.sayHello("Buvan")
h.sayHello()


