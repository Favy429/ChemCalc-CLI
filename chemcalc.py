# chemcalc.py - Chemical Engineerimg Calculator
# Author: [Onyebuchi Favour Chioma] | Week 1 portfolio project

def display_menu():
    """Display the main calculator menu."""
    print("=" * 50)
    print("    CHEMCALC - Engineering Calculator")
    print("=" * 50)
    print("1. Temperature Conversion (C/F/K)")
    print("2. Pressure Conversion (atm/kPa/bar)")
    print("3. Ideal Gas Law (PV = nRT)")
    print("4. Concentration (C = n/V)")
    print("5. Safety Level Checker")
    print("6. Exit")
    print("-" * 50)
def celsius_to_all(celsius):
    """Convert celsius to F and K"""
    f = (celsius * 9/5) + 32
    k = celsius + 273.15
    return f, k
def Ideal_Gas(P, V, n, T):
    """Solve PV = nRT for unknown (pass 1) for unknown."""
    R = 8.314 #J/(mol * K)
    if P == 0: return (n * R * T) / V
    if V == 0: return (n * R * T) / P
    if n == 0: return (P * V) / (R * T)
    if T == 0: return (P * V) / (R * T)

def main():
    """Main program loop"""
    while True:
        display_menu()
        choice = input("Select (1 - 6): ").strip()
        if choice == "6":
            print("Goodbye!")
            break
        # Add each option here...
        input("\n Press Enter to continue...")
if __name__ == "__main__":
    main()


def convert_temperature():
    """Convert temperature between celsius, fahrenheit, and kelvin."""
    value = float(input("Enter a value: "))
    unit = (input("Enter a unit. (C/F/K): "))
    if unit == "C":
        fahrenheit = (value * 9/5) + 32
        kelvin = value + 273.15
        print(f"{value}℃ = {fahrenheit}°F")
        print(f"{value}℃ = {kelvin}K")
    elif unit == "F":
        celsius = (value - 32) * 5/9
        kelvin = celsius + 273.15
        print(f"{value}°F = {celsius:.2f}℃")
        print(f"{value}°F = {kelvin:.2f}K")
    elif unit == "K":
        celsius = value - 273.15
        fahrenheit = (celsius * 9/5) + 32
        print(f"{value}K = {celsius:.2f}℃")
        print(f"{value}K = {fahrenheit:.2f}°F")
    else:
        print("Invalid unit. Input (C, F, or K) as a unit")
convert_temperature()


def Ideal_gas():
    R = 8.314
    """Ideal Gas Calculator (Handle P, V, n, T)"""
    unknown = input("Which variable is unknown? (P, V, n, T): ").upper()
    if unknown == "P":
        V = float(input("Volume (L): "))
        n = float(input("Moles (n): "))
        T = float(input("Temperature (K): "))
        P = (n * R * T) / V
        print(f"Pressure = {P:.2f}atm")
    elif unknown == "V":
        P = float(input("Pressure (atm): "))
        n = float(input("Moles (n): "))
        T = float(input("Temperature (K): "))
        V = (n * R * T) / P
        print(f"Volume = {V:.2f}L")
    elif unknown == "N":
        P = float(input("Pressure (atm): "))
        T = float(input("Temperature (K): "))
        V = float(input("Volume (L): "))
        n = (P * V) / (R * T)
        print(f"Moles = {n}: ")
    elif unknown == "T":
        P = float(input("Pressure (atm): "))
        V = float(input("Volume (V): "))
        n = float(input("Moles (n): "))
        T = (n * R) / (P * V)
        print(f"Temperature = {T}: ")
    else:
        print("Invalid choice. Select a valid variable")
Ideal_gas()
while True:
    try:
        value = float(input("Enter a valid number: "))
        break
    
    except ValueError:
        print("Numbers only. Try again.")
print("Valid input received.")

# pip install colorama

from colorama import Fore, Style

print(Fore.GREEN + "System Safe")
print(Fore.YELLOW + "Warning")
print(Fore.RED + "Danger")

print(Style.RESET_ALL)