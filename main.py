unit = input("Is the temperature in Celcius or Fahrenheit? (Enter 'C' / 'F'): ")
temperature = float(input("Enter the temperature: "))

if unit == 'C':
    temperature = round(((temperature * 9 / 5) + 32), 1)
    print(f"Temperature in Fahrenheit is: {temperature}°C")
elif unit == 'F':
    temperature = round(((temperature -32) * 5 / 9), 1)
    print(f"Temperature in Celcius is: {temperature}°F")
else:
    print(f"{unit} is an Invalid unit entered!")
