x = 3  
y = 5 
print(x+y)

x = 9 

print(x+y)
name = 'Shubham'

print('Hello ', name)

print(name[0]) 
print(name[-1]) # start from end will print last char
print(name[1:5]) # will print from char 1 to 5  "hubh"
print(name[:5]) # will print from char start to 5  "Shubh" it wont print 5th char it will exclude last char
print(name[0:]) # will print from char start to end  "Shubham" 

# Strings are immutable 

print(len(name))

a = 10 
b = a 

print(id(a),id(b))   #if variable have same data will refer to same object so it have same id 

k =  10 
print(id(k))

# to declare constant we can not make it constant but we can show inteenstion for that to make variable capital 
PI = 3.14


