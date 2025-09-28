try:
    age=int(input("Enter the age: "))
    if(age==int):
          print("You entered the correct age")
    else:
         raise ValueError
except ValueError:
    print("Enter your age in a whole number ONLY!")