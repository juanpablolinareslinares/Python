# Conversiones implicitas

num1 = 20
num2 = 30.5

num1 = num1 + num2
print(num1)
print(type(num1))
print(type(num2))

# Conversiones explicitas

num3 = 5.8
print(num3)
print(type(num3) )
num4 = int(num3)
print(num4)
print(type(num4))
edad = input("Cual es tu edad? ")
print(type(edad))
edad = int(edad)
print(type(edad))
nueva_edad = edad + 5
print("Tu edad en 5 años sera: ", nueva_edad)