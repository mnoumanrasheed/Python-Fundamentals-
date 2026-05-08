#take 3 name from user and display in list
name=[]
name.append(input('enter 1st name'))
name.append(input('enter 2nd name'))
name.append(input('enter 3rd name'))
print(name)
#check list palindrome  or are not 
list3=[1,2,1]
copy_list=list3.copy()
copy_list.reverse()
if(copy_list==list3):
    print('list is plaindrome')
else:
    print("not palindrome")
#count nbr of students with grade A
grade=('A','B','A','E','A','C','A')
print(grade.count('A'))
#store value and sort A to E
grade1=['A','B','A','E','A','C','A']
grade1.sort()
print(grade1)