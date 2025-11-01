#sets contain only unique elements and are enclosed { } brackets
a = [1,2,2,3,3,4,5]
b = set(a)
print (b)

# access the elements of the set
#print (b[3])  --- it will throw an error because it is not possible to access the element

#check if the element exists in set or not
if 4 in b:
    print ("the element exists")
else:
    print("the element does not exist")

#adding elements to the set
a1 = []
b1 = set(a1)
b1.add(1)
b1.add(2)
b1.add(3)
b1.add(3)
b1.add(4)
b1.add(5)
print (b1)

#remove the elements from the set
b1.remove(5)
print (b1)
#b1.remove(6) #throws error if element  is not present
#print (b1)

b1.discard(4)
print(b1)
b1.discard(6) #does not throw up a error even if an element is not present in the set
print (b1)

#set operator
#union(|) means addition of sets
a = {1,2,3,4,5,6,7}
b = {2,4,6,7,8,9}
print (a.union(b))
print (a|b)

#intersection(&) - means that common elements between two sets

print (a.intersection(b))
print (a&b)

#difference(-)  ---- means the unique elements which is only present in a and not in b
print (a.difference(b))
print (a-b)

#symmetric difference(^) --- means union - intersection 
print (a.symmetric_difference(b))
print (a^b)








