#create a python function that checks if a number is odd or even
def check(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"     
#test the function
print(check(3))  # Output: Even
