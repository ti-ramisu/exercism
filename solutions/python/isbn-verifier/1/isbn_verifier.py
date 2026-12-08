def is_valid(isbn):
    numbers = ""
    for char in isbn:
        if char == "-":
            continue
        if char not in "0123456789X":
            return False
        numbers += char
    total = 0
    weight = 10
    for digit in numbers:
        if digit == "X" and weight != 1:
            return False
        total = total + "0123456789X".index(digit) * weight
        weight -= 1
    return weight == 0 and total % 11 == 0
