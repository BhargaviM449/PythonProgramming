# tuple is a collection which is ordered and unchangable
#In python tuples are written with round brackets. ()
#tuple is immutable and we cannot change the below things
#we cannot modify existing value
#we cannot append new value
#we cannot insert a new value
#we cannot remove a value


#Creating tuple
fruits = ("apple", "banana", "cherry","berries","oranges", "mango", "grapes")
print(fruits)

#Access tuple items
print(fruits[0])
print(fruits[-1])
print(fruits[0:2])
print(type(fruits))

#range of indexes
print(fruits[1:3])
print(fruits[-4:-1])

#In tuple is immutable, so we cannot change the value, if you want to do any changes first it needs to convert into list- is mutable so we can do the changes and convert into tuple
fruits = ("apple", "banana", "cherry","berries","oranges", "mango", "grapes")
list_fruits = list(fruits)
list_fruits[0] = "papaya"
tuple_fruits = tuple(list_fruits)
print(tuple_fruits)

#reading tuple items using loop statement
for fruit in fruits:
    print(fruit)

#check if item exists(searching of item in tuple)
if "banana" in fruits:
    print("yes, banana")
else:
    print("no banana")

#Tuple Length - counting items in a tuple
print(len(fruits));

#Add items to tuple - not possible becoz tuple is immutable - cannot change values/items
# fruits[0] = "lemon"
# print(fruits)  #TypeError: 'tuple' object does not support item assignment


#copy tuple
mytuple= ("apple","banana", "cherry")
mytuple2 = mytuple
print(mytuple2)

#removing items from the tuple - not possible becoz tuple is immutable
# mytuple= ("apple","banana", "cherry")
# mytuple.remove("banana") #AttributeError: 'tuple' object has no attribute 'remove'
# print(mytuple)
# del mytuple
# print(mytuple)

#tuple join/concat
list1= ("a","b", "c")
list2 = (1,2,3)
tuple = list1 + list2
print(tuple)

#tuples comaprision
if list1 == list2:
    print("yes, tuples are equal")
else:
    print("no, tuples are not equal")







