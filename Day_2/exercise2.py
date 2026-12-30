# Use and operator to check if 'on' is found in both 'python' and 'dragon'
python = "python"

# dunder function is revoked for objects contains the contains 
# the function but for the object not having the dunder function it will throw errors

#print(python.__contains__("on"))

# hence 'in' keyword is used as it will check
#check the dunder functions if not present try diffirent methods 
# it will not give the error will give the binary result

if 'on' in python:
    print("'on' is present")
else:
    print("'on' is not present")
