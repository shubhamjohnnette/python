# touple is immutable
tup = (9,7,6,5,4)

print(tup[1])

# tup[1] = 23 # is not supported 

print(tup.count(7)) #will return the count of 7 

print(tup.index(6)) # will return the index of 6 

# set

# it is collection of unique elements 
# set uses hashing so its printing random value 
# indexing is not supported 
# it dosent support duplicate value 

s = {22,45,67,86,45,34,56}
print(s)
