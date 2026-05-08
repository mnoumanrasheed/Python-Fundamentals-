#print nbrs from 1 to 100
for i in range(1,100):
    print(i)
#print from 200 to 1 
for j in range(100,0,-1):
    print(j)
# print table usig range and loop
n=int(input('enter nbr u want to print table'))
for k in range(1,11):
    print(k,"*",n,'=',n*k)
#pass statement(agr koi kam ni karna loop ya if else ko empty chorna ho tu use karta hn )
for k in range(1,11):
    pass
print('use ful work')
# find the sum of n nbr 
nbr=int(input('enter nbr'))
sum=0
for i in range(1,n+1):
    sum+=i
print(sum)
#find factoril
num=int(input("enter nbr u want to find factorail"))
fact=1
for i in range(num):
    fact*=i
print(fact)

    

