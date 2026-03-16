from pyscript import document, display

def login(event=None):
    username = document.getElementById('name').value
    password = document.getElementById('password').value

    msg = ""

    pl = (list(password))
    numl = len(pl)

    if username == "":
        msg = ("Please input username")
    else:
        if password =="":
            msg = ("Please input password")
        elif numl < 8:
            msg = ("Password must be 8 characters or more")
        elif numl >= 8:
            check_letter = any(c.isalpha() for c in password)
            if check_letter:
                msg = ("Log in Succesful, Welcome")
            else:
                msg = ("Must contain a letter")

    display(msg, target="output", append=False)