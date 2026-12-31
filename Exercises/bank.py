"""Exercise 3: Ask for a meal cost and a tip percentage. Print the tip"""
greeting=input("Input greeting:").strip().lower()
if greeting.startswith("hello"):
    print("0$")
elif greeting.startswith("h"):
    print("20$")
else:
    print("100$")