#Convert Fahrenheit to Celsius.
def fahr_to_celsius(fahr):
    return (fahr - 32) * (5 / 9)

#Convert Celsius to Kelvins
def celsius_to_kelvin(celsius):
    return celsius + 273.15

#Convert Fahrenheit to Kelvins
def fahr_to_kelvin(fahr):
    celsius = fahr_to_celsius(fahr)
    kelvin = celsius_to_kelvin(celsius)
    return kelvin

print('Boiling point of water in Kelvins:', fahr_to_kelvin(212.0))
