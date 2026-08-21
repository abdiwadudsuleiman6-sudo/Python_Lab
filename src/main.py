from utils import square, is_even, celsius_to_fahrenheit

def main():
    user_input = input("Enter a number to test: ")
    try:
        number = float(user_input)
    except ValueError:
        print("Please enter a valid number.")
        return

    print(f"Square: {square(number)}")
    
    if number.is_integer():
        print(f"Is even?: {is_even(int(number))}")
    else:
        print("Is even?: Parity check requires a whole number.")
        
    print(f"In Fahrenheit: {celsius_to_fahrenheit(number)}°F")

if __name__ == "__main__":
    main()
