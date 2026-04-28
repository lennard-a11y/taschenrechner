

def berechne(zahl1 , zahl2, operator):
    if operator == "+":
        return zahl1 + zahl2
    elif operator == "-":
        return zahl1 - zahl2
    elif operator == "*":
        return zahl1 * zahl2
    elif operator == "/":
        if zahl2 == 0:
            return "Fehler: Division durch 0 nicht möglich"
        return zahl1 / zahl2

def main():
    while True:
        eingabe = input("Zahl 1 (oder q zum Beenden)")
        if eingabe =="q":
            break
        zahl1 = float(eingabe)
        zahl2 = float(input("Zahl 2: "))
        operator = input("Operator (+, -, *, /): ") 
        ergebnis = berechne(zahl1, zahl2, operator)
        print("Ergebnis:", ergebnis)


main("5, 10, +")