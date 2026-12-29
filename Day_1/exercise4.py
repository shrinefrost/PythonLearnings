'''
Excercise 4: Take radius as user input and calculate the area.
Exercise 5: Use the built-in input function to get first name, last name, 
            country and age from a user and store the value 
            to their corresponding variable names.
'''


"Exercise 5:"
radius = int(input("enter radius of circle: "))
print(type(radius)) #default input we get is str always need to type cast it 
print(f'area of circle: {radius*radius*3.14}')


"Exercise 6: "

firstName = input("enter your firstname: ")
LastName = input("enter your lastname: ")
country = input("enter your country: ")
age = int(input("enter your age: "))

print(f'your name: {firstName+ " " +LastName}')
print(f'your age is : {age}')
print(f'your country is: {country}')