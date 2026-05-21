#1 
def get_volume_of_cuboid(length, width, height):
    return length * width * height
#2
def area_or_perimeter(l , w):
    if l == w:
        return l * w
    else:
        return (l + w) * 2
#3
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
#4
def other_angle(a, b):
    return 180-(a+b)
#5
def update_light(current):
    if current == "red":
        return "green"
    elif current == "yellow":
        return "red"
    else:
        return "yellow"