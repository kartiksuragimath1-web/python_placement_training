# dict={
#     "name":"kartik",
#     "usn":"2hn23cs039",
#     "rNo":38
# }
# print(dict)
# print(type(dict))

# dict={
#     101:"kartik",
#     102:"basayya",
#     103:"kartik",
#     104:"samarth",
#     "101":"pramod"
# }
# print(dict)
#with the help of the key we have to print the values
# a=dict[102]
# print(a)

#replace the old values by new values
# dict[101]="holly"
# print(dict)


#print the key x=0,1
# for x in dict:
#     print(x)

#only print values
# for x in dict.values():
#     print(x)

#printing the both key and values by the items() method
# for x,y in dict.items():
#     print(x,y)

#adding new key and value in the dict
# dict["ph"]=7483947443
# print(dict)


#pop() method remove pair by the specific key name
dict={
    101:"kartik",
    "usn":"2hn23cs039",
    "rNo":38
}
# dict.pop(101)
# print(dict)
#copy method to copy the dict to newdict
new=dict.copy()
print(new)

