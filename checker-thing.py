registration = input("Are you done with the registraion?")
if registraion == "Yes":

    clearance = input("Do you have clearance from the clinic?")
    if clearance == "Yes":
        grade = int(input("What is your Grade level"))

        if grade == 7:
            section = input("What is your section")
            if section == "Emerald":
                print("Welcome to Green Hornets")
            elif section == "Ruby":
                print("Welcome to Yellow Tigers")
            else:
                print("Please input a valid section")

        elif grade == 8: 
            section = input("What is your section")
            if section == "Emerald":
                print("Welcome to Red Bulldogs")
            elif section == "Ruby":
                print("Welcome to Blue Bears")
            else:
                print("Please input a valid section")

        elif grade == 9: 
            section = input("What is your section")
            print("Welcome to Red Bulldogs")
            elif section == "Ruby":
                print("Welcome to Blue Bears")
            else:
                print("Please input a valid section")

        elif grade == 10: 
            section = input("What is your section")
            if section == "Emerald":
                print("Welcome to Green Hornets")
            elif section == "Ruby":
                print("Welcome to Yellow Tigers")
            else:
                print("Please input a valid section")
    
    else:
        print("Please secure a clinic clearence")

else:
    print("Please register first")