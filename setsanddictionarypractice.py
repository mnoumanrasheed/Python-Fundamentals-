dict={
    'table':("a samll piece of furniture",'facts'),
    'cat':'a samll animal'
}
print(dict)
#find how many classes needed for the gievn subjects
set1={'java','python','java','c++','c',"javascript",'python','java'}
print(len(set1))
#enter 3 subjects from user in empty dictionary
collection={}
x=int(input('enter phy:'))
collection.update({"phy": x})
x=int(input('enter chem:'))
collection.update({"chem":x})
x=int (input('enter bio:'))
collection.update({"bio": x})
print(collection)
#save 9 and 9.0
values={9,'9.0'}
print(values)
val={
    ('float',9),
    ("int ",9.0)
}
print(val)