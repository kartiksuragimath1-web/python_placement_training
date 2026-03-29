# """conditional statement"""
# #simple if
# #WAP to accept  one single digitnand check the entred nuber is positive , negative , zero
# n=int(input("Enter single digit number:"))
# if n>0:
#     print("Enterd number is positive")
# if n<0:
#     print("negative number")
# if n==0:
#     print("ZERO")


""" logical OR operation """
#WAP to accpt the day and check the working day or weekend
k=input("Enter the day :")
if k=="saturday"or k=="sunday"or k=='SATURADAY'or k=='SUNDAY':
    print("Week End")
else:
    print("Working Day")
