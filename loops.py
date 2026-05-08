#while loop 
count =1 
while count<=5:
    print("Hello World",count)
    count +=1
print(count)
#print nbrs 1 to 10
i=1
while i<=10:
    print(i)
    i+=1
#reverse from 10 to 1
n=10
while n>=1:
    print(n)
    n-=1
# print tables 
t=1
innum=int(input('enter nbr u want to print table '))
while t<=10:
    print( t,"*",innum,"=",(innum*t))
    t+=1
#print elemnts of the following using loops 
num1=[1,4,9,16,25,36,49,64,81,100]
ind=0
indx=0
languages=['python','c','c++','java']

while ind< len(num1):
     print(num1[ind])
     ind+=1
    
while indx<len(languages):
    print(languages[indx])
    indx+=1

#search a number x in the tuple 
tup=(1,4,9,16,25,36,49,64,81,100)
dx=0
x=int(input('enter a nbr u want to find'))
while dx<len(tup):
   if(tup[dx]==x):
    print('value found at index',dx)
    break # this is used to break the loop 
   dx+=1
# countinue key word  ( the value we well be skip in this )
j=0
while j<=10:
    if(j==4):
     j+=1
     continue
    print(j)
    j+=1
odd=0
while odd<10:
   if(odd%2==0):
      odd+=1
      continue 
   print(odd)
   odd+=1