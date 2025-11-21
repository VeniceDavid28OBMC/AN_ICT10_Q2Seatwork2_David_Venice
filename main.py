from pyscript import document

subjects = ["Science", "Math", "English", "Filipino", "ICT", "PE"]
units = [4, 4, 4, 3, 3, 2]


def calculateGWA(event):

    firstname = document.getElementById("firstname").value
    lastname = document.getElementById("lastname").value
    gradesection = document.getElementById("gradesection").value

    science = float(document.getElementById("science").value or 0)
    math    = float(document.getElementById("math").value or 0)
    english = float(document.getElementById("english").value or 0)
    filipino= float(document.getElementById("filipino").value or 0)
    ict     = float(document.getElementById("ict").value or 0)
    pe      = float(document.getElementById("pe").value or 0)

    totalUnits = units[0] + units[1] + units[2] + units[3] + units[4] + units[5]
    totalGWA = (science * units[0] + math * units[1] + english * units[2] + 
                filipino * units[3] + ict * units[4] + pe * units[5]) / totalUnits

    document.getElementById("res").innerText = (
        f"Student Name: {firstname} {lastname}\n"
        f"Grade & Section: {gradesection}\n\n"
        f"{subjects[0]} : {science}\n"
        f"{subjects[1]} : {math}\n"
        f"{subjects[2]} : {english}\n"
        f"{subjects[3]} : {filipino}\n"
        f"{subjects[4]} : {ict}\n"
        f"{subjects[5]} : {pe}\n\n"
    )
    
    document.getElementById("gwa").innerHTML = f"Your GWA is: {totalGWA:.2f}"

