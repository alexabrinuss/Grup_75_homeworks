#1
def merge_arrays(arr1, arr2):
    return sorted(set(arr1 + arr2))

#2
def switch_it_up(number):
    if number == 0:return "Zero"
    elif number == 1:return "One"
    elif number == 2:return "Two"
    elif number == 3:return "Three"
    elif number == 4:return "Four"
    elif number == 5:return "Five"
    elif number == 6:return "Six"
    elif number == 7:return "Seven"
    elif number == 8:return "Eight"
    else:return "Nine"

#3
def sum_mix(arr):
    numbers=0
    for i in arr:
        numbers += int(i)
    return numbers

#4
def sum_mix(arr):
    numbers=0
    for i in arr:
        numbers += int(i)
    return numbers