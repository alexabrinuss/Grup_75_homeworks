#N1
def bool_to_word(boolean):
    if boolean == True:
        return "Yes"
    else:
        return "No"
#N2
def count_by(x, n):
    result = []
    for i in range(1,n+1):
        result.append(x*i)
    return result
#N3
def type_validation(variable, _type):
    return type(variable) == eval(_type)
#N4
def two_decimal_places(n):
    return round(n,2)
#N5
def distinct(seq):
    res = []
    for i in seq:
        if i not in res:
            res.append(i)
        else:
            continue
    return res