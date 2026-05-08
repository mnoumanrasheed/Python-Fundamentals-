str='i am Nouman'
for chr in str:
    print(chr)
num=[1,3,5,7,3,2,68,65,4,3,2,1]
for val in num:
    print(val)

# using for loop 
loo=[1,4,9,16,25,36,49,64,81,100]
for v in loo:
    print(v)
#find X using for loop
y=(1,4,9,16,25,36,49,64,81,100)
x=int(input('enter nbr u want to find'))
ind=0
for el in y:
    if(el==x):
        print('value find at index',ind)
    ind+=1
else:
    print('value not found ')
#range funtion it print the sequence of nbr from 0 to onword 
seq=range(10)
for j in seq:
    print(j)
#we also print ind nbr in this 
print(seq[0])
print(seq[3])
# range funtion 
s=range(2,20,3)#first value is start condition and second is stop 
                #and last is size (step) ka ak dafa ma kitna increase karna ha
for f in s:
    print(f)