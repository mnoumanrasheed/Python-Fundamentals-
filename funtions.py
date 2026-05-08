#funtion definition 
def sum3(a,b,c):
    sum1=a+b+c
    print(sum1)
    return sum1


#calulate average of 3 nbrs
def avr(a,b,c):
    av=(a+b+c)/3
    print(av)
    return av
avr(4,5,7)
sum3(9,6,8)
#print lenght of list
cities=['bhalwal','multan','karachi','lahore']
def l(list):
    print(len(list))
l(cities)
#print elememts of a list in a single line (list is the parameter )
def el(list):
    for ele in cities:
        print(ele,end=" ")
el(cities)
#find factorial 
def fac(nbr):
    f=1
    for item in range(1,nbr+1):
        f*=item
    
    return f    
print(fac(5))
#convert USd into pkr
def convert(rs):
    b=rs*280
    print(b)
usd=int(input("enter amount in usd"))
convert(usd)
# take input and answer is this even or odd 
def even(k):
    if(k%2==00):
        print("nbr is even")
    else:
        print("nbr is odd")
number=int(input("enter nbr "))
even(number)


