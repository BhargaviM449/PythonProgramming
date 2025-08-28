##mutable - cannot change the value of the variable
##immutable - can change the value of the variable
#strings are immutable
#if the value is changed after update then it is immutable

#ways of creating string variables
str="hello"
print(id(str));
str=str+"programming"
print(id(str));

#slicing
str="Bread"
print(str[1:3])
print(str[:4])
print(str[2:])
print(str[2:-1]) #it will remove last one character
print(str[1:-2]) #it will remove last two chars

#ord() and chr()
print(ord('B')) #returns ASCII code of the character
print(chr(66)) #returns character represnted by a ASCII number


#min(), max(), len()
print(max(str));
print(max(str));
print(len(str));

#in,not in operators
print("Bre" in str);
print("hello" in str);
print("hello" not in str);

#string comparision ==, <=, >= !=, <, >
print(str == "hi");

#Testing Strings True/False isalnum(), isalpha(), isdigit(), isidentifier(), islower(), isupper(), isspace()
a = 'hi'
print(a.isalnum())

#searching for substring
s = "python programming"
print(s.endswith("ing"));
print(s.startswith("python"));
print(s.find("hon"));
print(s.find("le")); #not found the value it will give -1
print(s.count("p"));

#converting strings into different formats
print(s.capitalize());
print(s.upper());
print(s.lower());
print(s.title());
print(s.swapcase())
print(s.replace("programming", "program"));

#Reverse a string
name = "Python";
rev_str = ""
for i in name:
    rev_str = i + rev_str;
print(rev_str);






