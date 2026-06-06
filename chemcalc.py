"""
# chemcalc.py - Chemical Engineering Calculator
# Author: Onyebuchi Favour Chioma
# Week 1 Portfolio Project


Features:
- Temperature Conversion
- Pressure Conversion
- Ideal Gas Law Calculator
- Concentration Calculator
- Safety Level Checker
"""

from colorama import Fore, Style, init
GAS_CONSTANT = 8.314  # J/(mol·K)

init(autoreset=True)

def get_float(prompt):
    """Safely get a numeric input from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Numbers only. Please try again.")

def display_menu():
    """Display the main calculator menu."""
    print("\n" + "=" * 50)
    print("      CHEMCALC - Engineering Calculator")
    print("=" * 50)
    print("1. Temperature Conversion (C/F/K)")
    print("2. Pressure Conversion (atm/kPa/bar)")
    print("3. Ideal Gas Law (PV = nRT)")
    print("4. Concentration (C = n/V)")
    print("5. Safety Level Checker")
    print("6. Exit")
    print("-" * 50)

def convert_temperature():
    """Convert temperatures between Celsius, Fahrenheit and Kelvin."""
    value = get_float("Enter temperature value: ")
    unit = input("Enter unit (C/F/K): ").upper()


    if unit == "C":
        f = (value * 9 / 5) + 32
        k = value + 273.15
        print(f"{value}°C = {f:.2f}°F")
        print(f"{value}°C = {k:.2f} K")

    elif unit == "F":
        c = (value - 32) * 5 / 9
        k = c + 273.15
        print(f"{value}°F = {c:.2f}°C")
        print(f"{value}°F = {k:.2f} K")

    elif unit == "K":
        c = value - 273.15
        f = (c * 9 / 5) + 32
        print(f"{value} K = {c:.2f}°C")
        print(f"{value} K = {f:.2f}°F")

    else:
        print("Invalid unit. Use C, F, or K.")


def pressure_conversion():
    """Convert pressure units."""
    value = get_float("Enter pressure value: ")
    unit = input("Enter unit (atm/kPa/bar): ").lower()

    if unit == "atm":
      print(f"{value} atm = {value * 101.325:.2f} kPa")
      print(f"{value} atm = {value * 1.01325:.2f} bar")

    elif unit == "kpa":
      print(f"{value} kPa = {value / 101.325:.4f} atm")
      print(f"{value} kPa = {value / 100:.4f} bar")

    elif unit == "bar":
      print(f"{value} bar = {value / 1.01325:.4f} atm")
      print(f"{value} bar = {value * 100:.2f} kPa")

    else:
      print("Invalid unit. Use atm, kPa, or bar.")

def ideal_gas():
    """Solve the Ideal Gas Law."""

    unknown = input("Which variable is unknown? (P, V, n, T): ").upper()

    if unknown == "P":
      V = get_float("Volume (m³): ")
      n = get_float("Moles (mol): ")
      T = get_float("Temperature (K): ")
      if V == 0:
       print("Volume cannot be zero.")
       return
      P = (n * GAS_CONSTANT * T) / V
      print(f"Pressure = {P:.2f} Pa")

    elif unknown == "V":
      P = get_float("Pressure (Pa): ")
      n = get_float("Moles (mol): ")
      T = get_float("Temperature (K): ")
      if P == 0:
        print("Pressure cannot be zero.")
        return
      V = (n * GAS_CONSTANT * T) / P
      print(f"Volume = {V:.4f} m³")

    elif unknown == "N":
      P = get_float("Pressure (Pa): ")
      V = get_float("Volume (m³): ")
      T = get_float("Temperature (K): ")
      if T == 0:
        print("Temperature cannot be zero.")
        return
      n = (P * V) / (GAS_CONSTANT * T)
      print(f"Moles = {n:.4f} mol")

    elif unknown == "T":
      P = get_float("Pressure (Pa): ")
      V = get_float("Volume (m³): ")
      n = get_float("Moles (mol): ")
      if n == 0:
        print("Moles cannot be zero.")
        return
      T = (P * V) / (n * GAS_CONSTANT)
      print(f"Temperature = {T:.2f} K")

    else:
      print("Invalid option.")

def concentration():
    """Calculate concentration using C = n/V."""
    n = get_float("Number of moles (mol): ")
    V = get_float("Volume (L): ")

    if V == 0:
      print("Volume cannot be zero.")
      return

    C = n / V
    print(f"Concentration = {C:.4f} mol/L")

def safety_checker():
    """Simple safety level checker."""
    temperature = get_float("Enter process temperature (°C): ")

    if temperature < 50:
      print(Fore.GREEN + "SAFE")

    elif temperature < 100:
      print(Fore.YELLOW + "WARNING")

    else:
      print(Fore.RED + "DANGER")

    print(Style.RESET_ALL)


def main():
    """Main program loop."""
    while True:
        display_menu()
        choice = input("Select (1 - 6): ").strip()

        if choice == "1":
            convert_temperature()

        elif choice == "2":
            pressure_conversion()

        elif choice == "3":
            ideal_gas()

        elif choice == "4":
            concentration()

        elif choice == "5":
            safety_checker()

        elif choice == "6":
            print("Thank you for using ChemCalc.")
            break

        else:
            print("Invalid selection.")

        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
