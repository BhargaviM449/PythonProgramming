##Conditional statements - if, if else, elif
#Person is Eligible to Vote or not
person_age = 28;
if(person_age >= 18):
    print("Person is Eligible to vote")

else:
   print("person is not eligible to vote ");

#Find an number is even or odd
number = 10;

if(number%2 == 0):
    print("an number is an even number");
else:
    print("an number is an odd number");

#multiple statements using elif
weekno = 2;
if(weekno == 1):
    print("sunday")
elif(weekno == 2):
    print("monday")
elif(weekno == 3):
    print("tuesday")
elif(weekno == 4):
    print("wednesday")
elif(weekno == 5):
    print("thursday")
elif(weekno == 6):
    print("friday")
elif(weekno == 7):
    print("saturday")
else:
    print("no such weekno")

#check the given number is positive or negative
a = -8;
if(a>=0):
    print("a is positive");
else:
    print("a is negative");

#check the largest of 2 numbers
x = 19;
y = 29;
if(x>y):
    print("x is greater than y");
else:
    print("x is less than y");

#check the largest of 3 numbers
n1 = 10;
n2 = 20;
n3 = 30;

if(n1>n2 and n1>n3):
    print("n1 is largest")
elif(n2>n1 and n2>n3):
    print("n2 is largest")
elif(n3>n1 and n3>n2):
    print("n3 is largest")

#print week name
weekname = "monday";
if(weekname == "sunday"):
    print(1);
elif(weekname == "monday"):
    print(2);
elif(weekname == "tuesday"):
    print(3);
elif(weekname == "wednesday"):
    print(4);
elif(weekname == "thursday"):
    print(5);
elif(weekname == "friday"):
    print(6);
elif(weekname == "saturday"):
    print(7);
else:
    print("no such weekno");






