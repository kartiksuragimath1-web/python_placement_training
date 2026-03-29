"""logic building for the day3 placement trainng section"""
# for i in range(1,5):
#     if i==3:
#         break   #terminate the loop using the break
#     print(i)

# for i in range(1,5):
#     if i==3:
#         continue  #continue the loop using the continue command
#     print(i)

# list=[10,20,30,40,50,60]
# for i in list:
#     print(i)

# cart=[10,20,200,300,800,60,700]
# for i in cart:
#     if i>400:
#         print("this my purchased cart item")
#         continue
#     print(i)

""" WAP to calculate the sum of list elements"""
# list=[1,2,3,4,5,6,7,8,9,10]
# sum=0
# for i in list:
#     sum+=i
# print("the sum=",sum)

# name="kartik"
# A=""
# for i in range(-1):
#     if i not in A:
#         A+=i
# print(A)

# name = "kartik"
# A = ""
# for i in name:
#     if i not in A:
#         A += i
# print(A[::-1]) #for reverse the string

# roll=[3,5,7,1,11,4,5,2]
# for x in roll:
#     if x==2 or x==4 or x==6 or x==8 or x==10:
#         print("even no is found",x)
#         break

# s="" 
# s1=s.replace("default","easy")
# print(s1)
# s="ababababab"
# s1=s.replace("a","b")
# print(s1)

# x=['A','B','C']
# Y=['A','B','C']
# Z=[1,2,3,4]
# print(x==Y)
# print(x==Z)
# print(x!=Z)

"""index method is use to find the index number"""
# val=[1,2,3,5,5,5,1,2,4,4,6,6]
# print(val.index(1))      
# print(val.index(2))
# print(val.index(3))
# print(val.index(4))
# print(val.index(5))
# print(val.index(6))

# val=[1,2,3,5,5,5,1,2,4,4,6,6]
# print(val.count(1))
# print(val.count(2))
# print(val.count(3))
# print(val.count(4))
# print(val.count(5))
# print(val.count(6))
# print(val.count(7))

import datetime
date=datetime.datetime.now()
print("it's now:{:%d/%m/%Y-%H:%M:%S}".format(date))