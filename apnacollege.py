#Lists and Tuples

from typing import Tuple


marks=[45,67,89,90,54,43]
print(marks)
print(len(marks))
print(marks[0])
print(marks[1])

#List methods
#append- adds one element at the end
#sort- sorts in ascending order
#reverse- reverses the list
#insert-adds an element at the specific index

list=[2,1,3]
print(list.append(4)) 
print(list.sort())

print(list)
list.insert(1,5) # 1 is index and 5 is the elements to be added
list.remove(1) #removes elements 1 from the list
list.pop(1) #removes the elements at index 1


#For descending- print(list.sort(reverse=True))


#Tuples
# Tuple is immutable, just like strings,parenthesis instead of square brackets

tup=(1,)
print(type(tup)) #prints tuple in this case but if we remove comma it is not a tuple

#TUPLE METHODS
tup.index(el) #returns index of first occurrence 
tup.count(el) #counts total occurrences 
