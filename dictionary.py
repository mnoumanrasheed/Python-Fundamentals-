info={ #dictionaries are changeable(mutable)
    'value':"branded",
    'marks':[67,82,98,67], #in dicionary we store list as well as tuple
    'subjects':('python','c','java'),
    'name':'Nouman',
    34:45
}
print(info)
print(type(info))
print(info['subjects'])
print(info['marks'])
#addition
info['age']=35
#replace
info['value']='local'
print(info)
#null-dictionary and in this we also add some element 
null_info={

}
print(null_info)
null_info['name']='nomi'
null_info['age']=35
print(null_info)