#1
def abbrev_name(name):
    shedegi_shedeguri= ""
    i =0
    while i < len(name):
        if i == 0:
            shedegi_shedeguri = shedegi_shedeguri + name [i].upper()
        if i > 0:
            if name[i - 1] == " ":
                shedegi_shedeguri = shedegi_shedeguri + name[i].upper()
                i = i + 1
            initals = shedegi_shedeguri[0] + "." + shedegi_shedeguri[1]
            return shedegi_shedeguri
#2
def find_average(numbers):
    jami = sum(numbers)
    x = len(numbers)
    if numbers == []:
        return 0
    else:
        return jami / x
#3
def rps(p1, p2):
    if p1 == "scissors" and p2 == "paper":
        return "Player 1 won!"
    elif p1 == "scissors" and p2 == "rock":
        return "Player 2 won!"
    elif p1 == p2:
        return "Draw!"
    elif p1 == "paper" and p2 == "rock" :
        return "Player 1 won!"
    elif p1 == "paper" and  p2 == "scissors":
        return "Player 2 won!"
    elif p1 == "rock" and p2 == "paper":
        return "Player 2 won!"
    else:
        return "Player 1 won!"