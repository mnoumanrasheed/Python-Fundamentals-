marks=[40,89,78,56.8,45] #mutiple data type store in list 
print(marks)
print(type(marks))
print(marks[1])
print(len(marks))
student=['ali',40,39.9]
print(student)
#if u want to change the value in list 
student [0]= 'nomi'
print(student)
student[2]=20
print(student)
#list slicing 
marks1=[6,8,3,9,1,76,4,6,9]
print(marks1[1:4])
print(marks1[:6])
print(marks1[7:])
#add one element at the end
marks1.append(56)
print(marks1)
#sorting ascending
marks1.sort()
print(marks1)
list=['apple','banana','guava','pineapple']
list.sort()
print(list)
#decending
marks1.sort(reverse=True)
print(marks1)
list.sort(reverse=True)
print(list)
#reverse
marks1.reverse()
print(marks1)
#insert at any index
m=[3,7,5,8,0,53,6]
m.insert(4,45)
print(m)
#remove any given data it is not on indexing it directly remove the element if it is present
m.remove(0)
print(m)
#remove element according to index
m.pop(4)
print(m)