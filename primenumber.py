number = int(input("ENTER A NUMBER"))

for i in range (2,number):
    if number % i ==0:
     print("THIS IS NOT A PRIME NUMBER")
     break 
else:
    print("THIS IS A PRIME NUMBER")