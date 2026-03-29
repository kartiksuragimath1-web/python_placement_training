# a=50
# b=30
# c=20
# d=10
# print((a+b)*c/d)
# print((a-b)*(c/d))
# print(a+(b*c)/d)

# # Program to calculate Gross Salary with given percentages

basic = float(input("Enter Basic Salary: "))
hra = 0.30 * basic
ta = 0.40 * basic
da = 0.20 * basic
gross_salary = basic + hra + ta + da
print("Basic Salary:", basic)
print("HRA (30%):", hra)
print("TA (40%):", ta)
print("DA (20%):", da)
print("Gross Salary:", gross_salary)

# Program to calculate circumference of a circle

# radius = float(input("Enter radius: "))

# circumference = 2 * 3.14 * radius

# print("Circumference of circle:", circumference)

# # Program to calculate area of a circle

# radius = float(input("Enter radius: "))

# area = 3.14 * radius * radius

# print("Area of circle:", area)

# Program to convert Celsius to Fahrenheit

celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (9/5) * celsius + 32

print("Temperature in Fahrenheit:", fahrenheit)