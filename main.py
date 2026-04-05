# print("2 x 1 = 2")
# print("2 x 2 = 4")
# print("2 x 3 = 6")
# print("2 x 4 = 8")
# print("2 x 5 = 10")
# print("2 x 1 = 2 \n 2 x 2 = 4 \n 2 x 3 = 6 \n 2 x 4 = 8 \n 2 x 1 = 10")
# print("1 2 3 4 5 6 7 8 9 10")
num2=int(input("What number would you like to see the multiplication table for? "))
time=int(input("How many numbers should the code go on for? "))
output=""
for i in range(1, time+1):
    output=output+f"\n {num2} multiplied by {i} is equal to {num2*i}"
print(output)


