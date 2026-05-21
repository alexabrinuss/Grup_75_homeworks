#1
def get_count(sentence):
    count = 0
    wovels = "aeiou"
    for i in sentence:
        if i in wovels:
            count += 1
    return count
#2
def calculator(txt):
    niga = txt.split(" ")
    a = len(niga[0])
    b = len(niga[2])
    if niga[1] == "+":
        return (a + b)*"."
    elif niga[1] == "-":
        return (a - b)*"."
    elif niga[1] == "*":
        return (a * b)*"."
    else:
        return (a // b)*"."
#3
def disemvowel(string_):
    wovels = "AEIOUaeiou"
    for i in wovels:
        if i in string_:
            string_ = string_.replace(i,"")
    return string_
#4 L L Math

#5
def high_and_low(numbers):
    num = [int(x) for x in numbers.split()]
    hig = max(num)
    low = min(num)
    return str(hig) + " " + str(low)