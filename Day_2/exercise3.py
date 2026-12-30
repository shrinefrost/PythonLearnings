#Find the length of the text python and convert the value to float and convert it to string

pythonlen = len("python")

print(f"float value: {float(pythonlen)}")
print(f"str value: {str(pythonlen)}")

print("curiosity str to int value: ")


# int() trims outer spaces, checks for a +/- sign, and validates every character left-to-right;
# "576" passes all digit checks (0-9), while "suraj" fails on 's' and raises a ValueError.


suraj = "suraj"
print(f' integer value of suraj is:  {int(suraj)}')
print(f' integer value of 576 is:  {int("576")}')



