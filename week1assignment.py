# Humanized Basic Calculator

print("👋 Hello! Welcome to the Simple Calculator.")
print("You can add (+), subtract (-), multiply (*), or divide (/).")
print("-" * 50)

# Ask user for input
num1 = float(input("👉 Please enter your first number: "))
num2 = float(input("👉 Now enter your second number: "))
operation = input("🤔 What operation would you like to perform? (+, -, *, /): ")

print("\n📊 Calculating your result...\n")

# Perform calculation
if operation == "+":
    result = num1 + num2
    print(f"✅ Answer: {num1} + {num2} = {result}")
elif operation == "-":
    result = num1 - num2
    print(f"✅ Answer: {num1} - {num2} = {result}")
elif operation == "*":
    result = num1 * num2
    print(f"✅ Answer: {num1} × {num2} = {result}")
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"✅ Answer: {num1} ÷ {num2} = {result}")
    else:
        print("⚠️ Oops! Division by zero is not allowed.")
else:
    print("❌ Sorry, that’s not a valid operation. Please try again.")

print("\n🙏 Thanks for using the Simple Calculator. Have a great day!")
