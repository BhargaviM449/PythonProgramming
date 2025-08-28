#A set is a collection which is unordered and unindexed and mutable object. In python sets are written with curly brackets. {}

#Creating set collection
names = {"harry", "leo", "jim"}
print(names)

#accessing names from the set
for i in names:
    print(i)

#name exist in set or not
if "harry" in names:
    print("harry is in names")
else:
    print("harry is not in names")

#add a new name to the set using add() or update() methods
# add() - using add function we can add single item at a time
#update() - using update function we can add multiple items at a time
names.add("jeon")
print(names)
names.update(["keo","parry"])
print(names)

#Find number of names in a set
print(len(names))

#remove name from the list
names.remove("jim")
print(names)
names.discard("xyz") #if the name doesn't exists also it will not throw any error using discard()
print(names)

#clear all the items from set
# names.clear();
# print(names)
# del names
# print(names)

#joining 2 sets using union()
set1 = {"a", "b", "c"}
set2 = {1,2,3}
set3 = set1.union(set2)
print(set3)

#update()
set1.update(set2)
print(set1)

