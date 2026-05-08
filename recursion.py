# recursive funtions 
def rec(n):
    if(n==0):
        return
    print(n)
    rec(n-1)
rec(5)
def rec(n):
    if(n==10):
        return
    print(n)
    rec(n+1)
rec(5)
#factorail  by recursion
def fact (n):
    if(n==0 or n==1):
     return 1
    else:
         y=fact(n-1)*n
         
         return y
print(fact(5))
#recursive funtion to calculate the sum of 5 nbr 
def sum(n):
    s=0
    if(n==0):
        return 0
    return sum(n-1)+n
   
print(sum(5))
#print values of list 
def plist(list,indx=0):
    if(indx==len(list)):
        return
    print(list[indx])
    plist(list,indx+1)
fruits=['apple','grapes','banana','orange']
plist(fruits)






