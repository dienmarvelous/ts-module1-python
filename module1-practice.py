#Ask for the user nameprint (f"hello you are {age} years old")
#name = input("what is your name ").strip().title()
#first, second, third, fourth, fifth, rest=name.split(" ",6)
#print(f"hello, {first}")
#print(f"welcome, your last name is {rest} ")
#parts=name.split()
#print(f"hello {parts[0]}")
#print(f"your last name is {parts[-1]}")
#main()    

"""name=input("What is your full name").title()
parts=name.split()
rest=" ".join(parts[1:])
print(f"your first name is {parts[0]}, your other name is {rest}")
x=int(input("What's x? "))
y=int(input("What's y? "))
z=x+y
print(z)
x=float(input("What is the value of x?:"))
y=float(input("What is the value of y?:"))
z=x+y
print("The answer is:",round(z,2))
print(f"{z:.2f}")
print(f"{1000000:,}")
print(type("5"),type(5),type(5.0),type(True))
x=int(input("Input the value of x:"))
y=int(input("input the value of y:"))
if x > y:
    print("X is greater than y")
elif x<y:
    print("x is less than y")
else:
    print("x is equal to y")
Attendance=int(input("Input attendance score: "))
Score=int(input("Input Score: "))

if Score>100:
    print("Invalid Score. Please input a score <=100")
if Attendance<75:
    print ("F")
elif Score>=70:
    print("A")

elif Score>=60:
    print("B")
elif Score>=50:
    print("C")
elif Score>=40:
    print("D")
else:
    print("F")

def even_number(n):
    if n%2==0:
     return True
    else:
     return False
print(even_number(7))
def even_number(n):
    return n%2==0
print(even_number(9))
name=input("What is your name")
match name:
    case "Ada"| "Obi"| "Tolu" |"Effiong":
        print("Data Science")
    case "Effiong":
        print("Computer Science")
    case _:
        print("Who?")
attendance=float(input("Enter Attendance Score"))
score=float(input("Enter Exam Score"))
if attendance<=75:
    print("F: Attendance is below 75%")
else:
    match score:
        case s if s >100:
            print("Input valid score")
        case s if s >=80:
            print("A")
        case s if s >=60:
            print("B")
        case s if s >=50:
            print("C")
        case s if s >=40:
            print("D")
        case _:
            print("F")

i=0
while i<3:
    print("meow")
    i+=1

    def main():
    number = get_number()
    meow(number)


def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            return n


def meow(n):
    for _ in range(n):
        print("meow")


main()
student= ["Ada","Greatness","Goodness", "Dien", "Marvelous"]
for student in students:
    print(student)

for i in range(4):
    print(i, students[i])
for x in range(len(students)):
    print(x, students[x])
for y in sorted(students, reverse=True):
    print(students.index(y), y)

students = ["Ada","Greatness","Goodness", "Dien", "Marvelous"]
for i, position in enumerate(sorted(students, reverse=True), start=1):
    print(i, position)

students = ["Dien", "Marvelous", "Greatness", "Goodness", "Happiness"]
for student in range(len(students)):
    print(student, students[student])
students= ["Ada","Greatness","Goodness", "Dien", "Marvelous"]
for i in sorted(students, reverse=True):
    print(students.index(i), i)

#Dictionary
scores= {"Ada":65, "Goodness":75, "Greatness":85, "Marvelous":95, "Dien":105}
for i, (name, score) in enumerate(sorted(scores.items(), reverse=True), start=1):
    print(i, name, score)
students= [
            {"name":"Ada", "score":65, "city":"Lagos"},
           {"name":"Goodness", "score":75, "city":"Abuja"},
            {"name": "Greatness", "score":85, "city":"PortHarcourt"},
            {"name": "Marvelous", "score":95, "city":"Enugu"},
             { "name":"Dien", "score":"N/A", "city":"Jalingo"},
]
print(f"{'Name':<15}{'Score':<10}{'City':<18}")
print("-"*(15+10+18))

for student in students:
    print(f"{student['name']:<15}{student['score']:<10}{student['city']:<18}")


#handling an error: This displays "X is not an integer", instead of failing or displaying ValueError
try:
    x= int(input("what is x?:"))
except ValueError:
    print("X is not an integer")
else:
    print(f"x is {x}")
#1: To keep asking untill an integer is inputed: use "while True" to create a loop and "break" to break the loop when the right input is receved
while True:
    try:
        x= int(input("What is x?:"))
    except ValueError:
        print("x is not an integer")
    else:
        break
print(f"x is {x}")

#2: Second version of the above:

def main():
    Name = input(f"What is your name?:")
    Country=input(f"What is your Country?:")
    Age=get_int(f"What is your age?:")
    House_Number=get_int(f"What is Your house Number?:")
    Address=input(f"Type your address:")
    print()
    print(f"Name:        {Name}")
    print(f"Country:     {Country}")
    print(f"Age:         {Age}")
    print(f"Adress:     {House_Number} {Address}")

def get_int(prompt):
    while True:
        try:
           return int(input(prompt))
        except ValueError:
            print("Please input a whole number")
main()

#1 To ensure only text is inputed and only integers where necessary

def main():
    first_name=get_text("What is your first name?:")
    sur_name=get_text("What is your surname?:")
    age=get_int("What is your age?:")
    house_number=get_int("What is your house number?:")
    address=input("What is your address?:")

    print()
    print(f"Name:      {first_name} {sur_name}")
    print(f"Age:        {age}")
    print(f"Address:       {house_number}, {address}")

def get_text(text_input):
    while True:
            text=input(text_input)
            if text.isalpha():
                return text
            print("Please input only text")
def get_int(int_input):
    while True:
        try:
            return int(input(int_input))
        except ValueError:
            print("Please input only integers")
main()

#2 another version, to remove spaces inbetween because they are can be read as not text

def main():
    first_name=get_text("What is your first name?:")
    sur_name=get_text("What is your surname?:")
    age=get_int("What is your age?:")
    house_number=get_int("What is your house number?:")
    address=get_text("What is your address?:")

    print()
    print(f"Name:     {first_name} {sur_name}")
    print(f"Age:       {age}")
    print(f"Address:      {house_number}, {address}")

def get_text(text_input):
    while True:
        text=input(text_input).strip()
        if text.replace(" ", "").isalpha():
            return text
        print("Please type only text")

def get_int(int_input):
    while True:
        try:
            return int(input(int_input))
        except ValueError:
            print("Please enter only integer")

main()

# Another version that allows the text input for address to accept spaces, commas, numbers, full stops, etc.

def main():
    first_name=get_text("What is your first name?:")
    sur_name=get_text("What is your surname?:")
    age=get_int("What is your age?:")
    address=get_address("What is your address?:")

    print()
    print(f"Name:     {first_name} {sur_name}")
    print(f"Age:       {age}")
    print(f"Address:    {address}")

def get_text(text_only):
    while True:
        text=input(text_only).strip()
        if text.replace(" ", "").isalpha():
            return text
        print("Please type only text")

def get_int(int_only):
    while True:
        try:
            return int(input(int_only))
        except ValueError:
            print("Please enter only intergers")

def get_address(address):
    while True:
        text=input(address).strip()
        if text:
            return text
        print("Please enter a valid address")
main()

#Using the random module
#version 1
import random
coin = random.choice(["Head", "Tail"])
print(coin)

#version 2: wrap everything inside print function
import random
print(random.choice(["Head", "Tail"]))
print(random.randint(1,10))
cards=["Jack","Queen","King"]
random.shuffle(cards)
print(cards)

import statistics
numb=statistics.mean([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(numb)
from statistics import mean, median
scores=[10,29,36,45,34,67,89,34,100]
print(mean(scores))

#sys function
import sys
if len(sys.argv)<2:
    sys.exit("Too few arguments")
for arg in sys.argv[1:]:
    print("Hello, your name is", arg)

def welcome(name, city):
print(f"Welcome, {name} from {city}!")

welcome("Ada", "Lagos")
welcome("Tobi", "Abuja")

def main ():
    hello("world")
    
#Dunder variable: __name__ stops main from running if another file imports the file with the code below
def hello(name):
   print(f"Hello, {name}")
if __name__=="__main__":
    main()

#Writing and Reading a file
name=input("What is your name?:")
with open("name.txt", "a") as file:
    file.write(f"{name}\n")

names=[]
with open("name.txt") as file:
    for line in file:
        names.append(line.rstrip())
for name in sorted(names):
    print(f"hello, {name}")"""