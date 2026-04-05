num2=int(input("What number would you like to see the multiplication table for? "))
time=int(input("How many numbers should the code go on for? "))
output=""
output = "\n".join(f"{num2} x {i} = {num2*i}" for i in range(1, time+1))
print(output)