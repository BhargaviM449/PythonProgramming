#looping statements - while loop to repeat the steps multiple times

#print 1 .... 10 numbers
a = 1; #initialization
while a<=10: #condition
    print(a)
    a=a+1; #increment
print("done");

#print 1 to 10 numbers in descending order
b = 10; #initilization
while b>=1: #condition
    print(b);
    b=b-1;
print("done");

#sum of first n numbers
c = int(input("enter a number: ")); #initialization
total = 0;
i = 1;
while i <= c:  #condition # 1 <= 4
    total = total + i;
    i = i + 1;
print("sum =", total);

# range must be used along with the forloop
#For loop print only even numbers upto 20
for j in range(0,21, 2): #0, 2,
    print(j);

# print 1... 10 in descending order
for k in range(10,0,-1): print(k);

# print 5,10,15,20....100
for l in range(5,101,5): print(l);

#jumping statements - break, continue
for m in range(1,10):
    if m == 5:
        break;
    print(m);

#continue
for p in range(1,10):
    if p == 5:
        continue;
    print(p);














