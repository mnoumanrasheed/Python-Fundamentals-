#nested dictionary 
students={
    'name':'ali',
    'subjects': {
        'chem':98,
        'phy':99,
        'bio':95,
    }
}
print(students)
print(students['subjects']['chem'])
print(students['subjects'])
#methods of dictionary
print(students.keys())
#type casting 
print(list(students.keys()))
#length of key  (first value which is presnt on left side is known as key)
print(len(students))
#on right side this is known as values 
print(students.values())
#type casting of values
print(list(students.values()))
#items( all values in pairs)
print(students.items())
print(list(students.items()))
#for ACESS ANY ITEM
pairs=list(students.items())
print(pairs[0])
print(pairs[1]) 
#get funtion
print(students['name'])#gives error when value is not present
print(students.get('name'))#gives npne when value in not presernt 
#print(students['name2'])#gives error when value is not present
print(students.get('name2'))#gives npne when value in not presernt 
#for addition key and value
students.update({'city': 'bhalwal'})
print(students)
#other method for addition
new_student={'city': 'bhalwal','class':'CS'}
students.update(new_student)
print(students)