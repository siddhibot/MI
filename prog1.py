location=input("enter room location(a/b):").upper()
A=input("enter a status:").capitalize()
B=input("enter b statue:").capitalize()
cost=0
while A=="Dirty" or B=="Dirty":
    if location=="A":
        if A == "Dirty":
            print("Suck A")
            A="Clean"
        else:
            print("Move right")
            location="B"
    else:
        if B == "Dirty":
            print("Suck B")
            B="Clean"
        else:
            print("move right")
            location=="B"

    cost+=1
    print("Room A:", A)
    print("Room B:", B)
    print("Path Cost:", cost)
    print("Goal Test: SUCCESS")
