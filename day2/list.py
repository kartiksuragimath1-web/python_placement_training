"""list description"""
# mylist=["kartik","basavraj","kiran",52,21,12,"raju","ramu"]
# print(mylist)
# print(type(mylist))
# print(mylist[0])
# print(mylist[1])
# print(mylist[2])
# print(mylist[0:1])
# print(mylist[1:2:1])
# print(mylist[:])
# print(mylist[::-1])

"""chnage the valuve of the list by the index number of the chnaging value"""
# mylist[2]="kandamma"
# print(mylist)

"""[in] is the membership operetion """
# if "kiran" in mylist:
#     print("yes he is avalable")
# else:
#     print("not in the list")

"""we represents the stack ,linkedlist,queue is represents in [list]"""

#append operetion
# mylist.append('kakuuu')
# mylist.append('karima')
# print(mylist)

"""if we have to add the value tat the specified position by the INSERT function"""

# mylist.insert(1,"mamu")
# print(mylist)

# mylist.remove("kartik")
# print(mylist)

"""cloning the list"""
# newlist=mylist.copy()
# print(mylist)
# print(newlist)

"""multidimentional list"""
# list=[['kartik','suragimath'],['50.22'],['xxxx',80800]]
# print(list)
# print(list[0][0])
# print(list[0][1])
# print(list[1][0])
# print(list[2][0])
# print(list[2][1])


"""it will the print the list by 2 times"""
# list1=["kartik","suragimath"]
# print(list1*2)
# list2=[20,25,35]
# print(list1+list2)

"""deleting the list valve by the index"""
# list=['kartik', 'suragimath', 20, 25, 35]
# del list[3]
# #del list #to delete the entire list but it not give the print of thr list will be the error 
# print(list)

"""clear function is use to clear the list data"""
# list=['kartik', 'suragimath', 20, 25, 35]
# list.clear()
# print(list)

"""type casting in  the list"""
# name="kartik"
# print(name)
# new=list(name)
# print(new)

"""reverse the list"""
# list=[1,2,3,11,12,25,6,5]
# list.reverse()
# print(list)

"""sorting the list"""
# list=[21,27,3,11,12,25,6,5]
# #list.sort() 
# list.sort(reverse=True)#for decending order
# print(list)
"""default sorting order for number is asendingorder
   for string is alphabetical
   list should contain homogenious
   data oterwise we will gwt type error
   python2 is firsst short number then string ffollow
"""

""" list alicing"""
list=[21,27,3,11,12,25,6,5]
newlist=list
print(id(list))
print(id(newlist))