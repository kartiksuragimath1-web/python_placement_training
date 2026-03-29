# set={'kartik', 'suragimath', 20, 25, 35}
# print(set)
# print(type(set))

"""Adding the value to the set"""
# set.add('ramu')
# print(set)

"""removeing the value in the set and if it present it will remove otherwise it will show any changes in that"""
# set.discard(3)
# print(set)

"""the remove function is use to remove the value in the set if it is not present in the set it will show the error"""
# set.remove(3)
# print(set)


"""set theory functions """
#UNION is use to combine the two sets 
# A={10,20,30,40,50}
# B={'kartik','suragimath','ramu','raju'}
# set=A.union(B)
# print(set)

# intersection use to  extract common element from the both the set
# A={10,20,30,40,50}
# B={1,20,30,4,5}
# print(A.intersection(B))

#diffrence is use to diffrent element of the first set ,if it is not present in the set 2 it print that element , if it is there it not print that values
# A={10,20,30,40,50}
# B={1,20,30,4,5}
# print(A.difference(B))

"""pop() is method is use to remove the object"""
A={10,20,30,40,50}
print(A.pop())
#clear() method is use to clear the data
print(A.clear())
