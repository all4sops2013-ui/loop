# for loop - when we know about the number of iterations

 for i range(1,10):
    print(i)



# while loop - when we don't know about the number of iterations

n=10
while n < 100:
    print(n)
    n=n+1



# to find out the sum of first 10 whole numbers
sum=0
for i in range(1,11):
    sum=sum+1
print(sum)



word2=""
word="welcome"
for i in word:
    word2=word2+i
    print(word2)



# shortcut for printing words backward
word="welcome"
word2=word[:: -1]
print(word2)



for i in range(1,10,2): # print the number after every 2 numbers
    print(i)



units = int(input("plz enter the number of units:"))
if units<20:
    bill=2.67*units

elif units<50 and units>20:
    bill=4.67*units

else:
    bill=7.5*units
print(bill)