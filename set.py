nums={1,3,5,7,8 ,"ali","abc",'ali'}#sets  elements are immutable and list and dictionaries are not allowed in set 
print(nums) # sets ignore mutiple values and are unordered output is different 
print(type(nums)) #sets mutabale but elements cannot be changed 
print(len(nums))
#empty sets 
collection=set()
print(collection)
print(type(collection))
collection.add(1)
collection.add(1)#double value ignore in sets 
collection.add('nomi')
collection.add(4)
collection.add(6)
collection.add((5,8,9,0,27))
print(collection)
#pop values any random
print(collection.pop())
print(collection.pop())
collection.clear()
print(collection)
print(len(collection))
#union and intersection of sets 
set1={1,2,3,4,5,6,}
set2={5,6,7,8,9}
print(set1.union(set2))
print(set1.intersection(set2))