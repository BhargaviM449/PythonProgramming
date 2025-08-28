#List is a collection of elements which are ordered and changable
#List are written with square brackets []
#List is mutable
list1 = ["a", "b", "c"]
list2 = ["apple", "banana", "oranges"]
mylist = list(); #empty list

print(mylist);
print(list1);
print(list2);

#Accessing items from the list
mylist=["apple", "banana", 1,'hi']; #index starts from 0
print(mylist[0]);
print(mylist[-1]);

#Range of indexes
vegetable = ["potato", "tomato", "chillies", "carrot"];
print(vegetable[1:3])
print(vegetable[-4: -1])

#change item value
vegetable[0] = "cabbage"
print(vegetable)

#read the list items using loop
for i in vegetable:
    print(i)

#check if the item present in the list or not
if "carrot" in vegetable:
    print("yes, it is there")
else:
    print("no, it is there")

#Counting number of items in a list using Length Function
print(len(vegetable));

#add new items into the list using append() or insert()
vegetable.append("pepper") #add an item at the end of the list
print(vegetable)

#add an item inbetween/middle of the list using insert()
vegetable.insert(1,"garlic")
print(vegetable)

#remove item from the list using pop() function
vegetable.pop(1) #here we should specify index not the value
print(vegetable)

#delete keyword
del vegetable[0];
print(vegetable)

#clear() function it will clear all the items from the list
vegetable.clear();
print(vegetable);

#copy items from one list to another list
fruits = ["apple", "banana", "oranges"]
print(fruits);
mylist = list(fruits);
print(mylist);

#copy items using copy() function
names = ["a", "b", "c"]
print(names)
copynames = names.copy();
print(copynames);

#combine/join lists
#using concatinate + operator
firstnames = ["leo","neo"];
lastnames = ["harry","karry"];
fullnames = firstnames + lastnames;
print(fullnames);

#using loop statement
list1 = ["a","b","c"]
list2 = ["A","B","C"]

for x in list2:
    list1.append(x)
print(list1)

#using extend()
list3 = ["a","b","c"]
list4 = [1,2,3]
list3.extend(list4)
print(list3)



















