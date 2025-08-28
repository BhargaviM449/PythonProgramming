#Dictionary is a another collection which is unordered, changeable(mutable) and indexed.
#In Python dictionaries are written with curly brackets, and they have keys and values.

#creating dictionary
mydic={'a':1,'b':2,'c':3}
print(mydic)

#Accessing items from the dictionary
print(mydic['a']);

vehicle = {
    'brand': 'Ford',
    'model': 'Mustang',
    'year': 1964
}
print(vehicle['brand']);
print(vehicle['model']);
print(vehicle['year']);

#using get() function we can extract value from the dictionary
print(vehicle.get('brand'));
print(vehicle.get('model'));
print(vehicle.get('year'));

#changing values from the dictionary
vehicle['year'] = 2020
print(vehicle)

#Reading keys and values from the dictionary using loop
for i in vehicle:
    print(i) #it prints only keys from dictionary

for j in vehicle:
    print(vehicle[j]) #it will print only values from the dictionary

for k in vehicle.values(): print(k) #it will alo print values from the dictionary

for x,y in vehicle.items(): print(x,y) #using items() function it will return values and keys using loop from the dictionary

#check if the key is exists in the dictionary or not
if 'brand' in vehicle:
    print(vehicle['brand'])
else:
    print('vehicle brand not found')

#find number of items in the dictionary
print(len(vehicle));

#adding items to the dictionary
vehicle['color'] = 'blue'
print(vehicle)

#remove items from the dictionary using pop() function or del keyword
del vehicle['color']
print(vehicle)

vehicle.pop('year')
print(vehicle)

#using del keyword we can delete the entire directory
# del vehicle;
# print(vehicle)

#if you want to delete the keys and values from the dictionary use clear()
# vehicle.clear()
# print(vehicle)

#without using copy() function
# vehicles = vehicle;
# print(vehicles);

#using copy() function
vehicles = vehicle.copy();
print(vehicles);

