# Завд 1
cub = lambda x: x ** 3
print(cub(3))

# Завд 2
multiple = lambda a, b: a % b == 0
print(multiple(10, 2))
print(multiple(15, 4))
print(multiple(20, 5))

# Завд 3
average = lambda a, b: (a + b) / 2
print(average(10, 20))

# Завд 4
celsius_to_fahrenheit = lambda c: c * 9 / 5 + 32
fahrenheit_to_celsius = lambda f: (f - 32) * 5 / 9
print(celsius_to_fahrenheit(25))
print(fahrenheit_to_celsius(77))

# Завд 5
hypotenuse = lambda a, b: (a ** 2 + b ** 2) ** 0.5
print(hypotenuse(3, 4))

# Завд 6
leap_year = lambda year: year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
print(leap_year(2024))
print(leap_year(1900))
print(leap_year(2000))

# Завд 7
maxim = lambda a, b, c: max(a, b, c)
print(maxim(10, 25, 15))