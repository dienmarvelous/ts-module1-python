"""Exercises
1. Ask for text and print it back in GIT ADD ,lowercase"""
while True:
    Text=input("Input Text in Caps:")
    if Text.isupper():
        break
    print("Capital Letters only")
print(Text.lower())