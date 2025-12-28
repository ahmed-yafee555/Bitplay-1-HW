def setornot(number, n):
    if number & (1 << (n - 1)):
        return 'Set bit'
    else:
        return "Not Set bit"

number = int(input("Enter a number :"))
position = int(input("Enter the position :"))
print(f"The {position} positioned bit of {number} is ===> {setornot(number, position)}")