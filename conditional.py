age=24
if(age>18):
    print("can drive")
    print("can vote ")

light="green"
if(light=='green'):
    print('go')
elif(light=='red'):
    print('stop')
else:
    print('READY')# indentation in python there is no {}
num=5
if(num<=2):
    print('value is graeter than 2')
elif(num<=5):
    print("value is greater than 5")
# practice question
marks= int(input("enter marks "))
if(marks >=90):
   grade ='A'
elif(marks >=80 and marks <90):
    grade='B'
elif(marks >=70 and marks <80):
    grade= "C"
else:
    grade='D'
print (grade)
#neting 
age=int(input('enter age'))
if (age>=18):
    if(age>=80):
        print("cannot drive")
    else:
        print("can  drive")
else:
    print(' you are not eligible')