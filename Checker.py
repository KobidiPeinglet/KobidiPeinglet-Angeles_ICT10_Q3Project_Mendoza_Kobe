from pyscript import document, display

def check(event=None):

    msg=""

    registration = document.querySelector('input[name="status"]:checked')
    registration = registration.value
    if registration == "Yes":

        clearance = document.querySelector('input[name="cert"]:checked')
        clearance = clearance.value
        if clearance == "Yes":
            grade = float(document.getElementById("grade").value)

            if grade == 7 or grade == 10:
                section = document.getElementById("section").value
                if section == "Emerald":
                    msg = ("Welcome to Green Hornets")
                elif section == "Ruby":
                    msg = ("Welcome to Yellow Tigers")
                else:
                    msg = ("Please input a valid section")

            elif grade == 8 or grade  == 9: 
                section = document.getElementById("section").value
                if section == "Emerald":
                    msg = ("Welcome to Red Bulldogs")
                elif section == "Ruby":
                    msg = ("Welcome to Blue Bears")
                else:
                    msg = ("Please input a valid section")

        elif clearance == "No":
            msg = ("Please secure a clinic clearence")

    elif registration == "No":
        msg = ("Please register first")

    else:
        msg = "Please Select Yes or No"

    display(msg, target="output", append=False)