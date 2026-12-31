"""Exercise 2: Ask for a meal cost and a tip percentage. Print the tip"""
Cost=float(input("Cost of item"))
tip_percentage=float(input("input tip percentage"))
tip=((tip_percentage/100)*Cost)
print(f"The tip is {tip:.2f}")