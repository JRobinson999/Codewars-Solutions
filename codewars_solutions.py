# Solution: Even or Odd

def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
    
    # Solution: Convert a Number to a String

def number_to_string(num):
    return str(num)

#Solution: Remove String Spaces 

# Solution: Remove String Spaces

def no_space(text):
    new_text = ""

    for letter in text:
        if letter != " ":
            new_text = new_text + letter

    return new_text

# Solution: Vowel Count

def get_count(text):
    count = 0

    for letter in text.lower():
        if letter in "aeiou":
            count += 1

    return count

