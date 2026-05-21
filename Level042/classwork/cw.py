#1
def basic_op(operator, value1, value2):
    if operator == '+':
        return value1 + value2
    elif operator == '-':
        return value1 - value2
    elif operator == '*':
        return value1 * value2
    else:
        return value1 / value2
#N2
def area_or_perimeter(l , w):
    if l == w:
        return l * w
    else:
        return (l + w) * 2
    
#N3
def points(games):
    points = 0
    for i in games:
        ixvniskata = i.split(':')
        first = int(ixvniskata[0])
        second = int(ixvniskata[1])

        if first > second:
            points += 3
        elif first == second:
            points += 1
        else:
            points += 0
    return points