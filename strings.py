str1="This is a line. \nwe are \tlearning python"
len1=len(str1)
print(len1)
print(str1)
#string cancatenation  and find length 
s="Hello"
w='world'
print(s+' '+w)
print(len(s))
#indexing 
str2="Hello World"
ch=str2[1]
print(ch)
print(str2[4])
#string slicing ( acessing part of string)
str3="Hello_World"
print(str3[2:6])
print(str3[3:7])
print(str3[6:])#start sa end tak
print(str3[:5])#0 sa la ka 4 tak
f="apple"
print(f[-3:-1])
#string functions
strg="i am stuyding python from Apna College"
print(strg.endswith('ge') )
print(strg.endswith("ing"))
print(strg.capitalize())
print(strg.replace("python","java"))
print(strg.replace('o','a'))
print(strg.find("from"))
# give the index where it first time found and the world which is not present 
# out put is -1 
print(strg.count('o'))