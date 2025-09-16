#Solution: Even or Odd
def even_or_odd(number: int) -> str:
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

#Solution: Convert a String to a Number!
def number_to_string(num: int) -> str:
    return str(num)

#Solution: Remove String Spaces
def no_space(text: str) -> str:
    return "".join(text.split())