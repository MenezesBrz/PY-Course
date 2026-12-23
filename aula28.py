name = input("What's your name? ")   
age = input("How old are you? ")

if name and age:
    print(f"Your name is {name}")
    print(f"your name inverted is {name[::-1]}")
    
    if ' ' in name:
            print("Your name has spaces")
    else:
            print("Your name doesn't have any space")
            
    print(f"Your name has {len(name)} words")
    print(f"The first letter of your name is {name[0]}")
    print(f"The last letter of your name is {name[-1]}")
else:
    print("Sorry, you left something empty.")