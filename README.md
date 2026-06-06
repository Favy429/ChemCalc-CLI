# ChemCalc-CLI
CLI Engineering Calculator built with Python
# Temperature Converter & Ideal Gas Calculator

## Project Description

This project is a command-line Python application that combines two engineering tools:

1. **Temperature Converter** – Converts temperatures between Celsius (°C), Fahrenheit (°F), and Kelvin (K).
2. **Ideal Gas Calculator** – Solves the Ideal Gas Law equation (PV = nRT) for any unknown variable: Pressure (P), Volume (V), Number of Moles (n), or Temperature (T).

The project was developed to strengthen Python programming skills while applying concepts from Chemical Engineering and scientific computing.

---

## Features

### Temperature Converter

* Convert Celsius to Fahrenheit and Kelvin
* Convert Fahrenheit to Celsius and Kelvin
* Convert Kelvin to Celsius and Fahrenheit
* User-friendly input prompts

### Ideal Gas Calculator

* Solve for Pressure (P)
* Solve for Volume (V)
* Solve for Number of Moles (n)
* Solve for Temperature (T)

### Error Handling

* Prevents crashes from invalid user input
* Handles non-numeric values safely
* Provides clear error messages and prompts users to try again

### Professional Structure

* Modular functions
* Docstrings for documentation
* Main menu interface
* Reusable code design

---

## Technologies Used

* Python 3
* Functions
* Loops
* Conditional Statements
* Exception Handling (`try/except`)
* Mathematical Calculations
* Command Line Interface (CLI)

Optional:

* Colorama (for colored terminal output)

---

## How to Run the Project

### 1. Clone or Download the Project

```bash
git clone https://github.com/Favy429/ChemCalc-CLI.git
cd ChemCalc-CLI
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Program

```bash
python chemcalc.py
```

### 4. Follow the Menu

Choose:

```text
1. Temperature Converter
2. Ideal Gas Calculator
3. Exit
```

and enter the required values.

---

## Example Usage

### Temperature Conversion

```text
Enter temperature value: 100
Enter unit (C/F/K): C

100°C = 212.00°F
100°C = 373.15 K
```

### Ideal Gas Calculator

```text
Which variable is unknown? P

Volume (L): 10
Moles (n): 2
Temperature (K): 300

Pressure = 4.93 atm
```

---

## Future Improvements

* Add pressure unit conversions
* Add mass and volume conversions
* Add chemical safety checker
* Save calculations to a file
* Add graphical user interface (GUI)
* Generate engineering reports
* Support SI and Imperial unit systems
* Add automated testing with pytest
* Package as a desktop application

---

## Learning Outcomes

This project demonstrates understanding of:

* Python fundamentals
* Functions and modular programming
* Scientific calculations
* Error handling
* User input validation
* Engineering problem solving
* Professional software structure

---

## Author

Chioma Favour Onyebuchi

Chemical Engineer transitioning into Python Development, Automation, Data Analysis, and Machine Learning.

