# ==================================================
# Strings Practice Assignment
# Student: Arturo Alvarez
# Course: Programming Fundamentals
# ==================================================

# --------------------------------------------------
# Problem 1: Full name formatter (name + initials)
# --------------------------------------------------
# Description:
# This program takes a full name entered by the user,
# removes extra spaces, fixes the letter case,
# and generates the initials for each word.
#
# Inputs:
# - full_name (string)
#
# Outputs:
# - Formatted name in title case
# - Initials in the format X.X.X.
#
# Validation:
# - Input must not be empty after strip()
# - Must contain at least two words
#
# Test cases:
# 1) Normal: "Arturo Alvarez" -> Arturo Guadalupe Alvarez Coronado | A.G.A.C
# 2) Edge case: "  Lizbeth Alvarez  " -> Lizbeth Alvarez | L.A.
# 3) Error: "   " -> Error: invalid input

full_name = input("Enter full name: ").strip()

if not full_name:
    print("Error: invalid input")
else:
    name_parts = full_name.split()
    if len(name_parts) < 2:
        print("Error: invalid input")
    else:
        formatted_name = " ".join(name_parts).title()
        initials = ""
        for part in name_parts:
            initials += part[0].upper() + "."
        print(f"Formatted name: {formatted_name}")
        print(f"Initials: {initials}")


# --------------------------------------------------
# Problem 2: Simple email validator (structure + domain)
# --------------------------------------------------
# Description:
# This program checks if an email address has a basic
# valid structure and prints the domain if it is valid.
#
# Inputs:
# - email_text (string)
#
# Outputs:
# - Valid email: True/False
# - Domain if valid
#
# Validation:
# - Must not be empty
# - Must contain exactly one '@'
# - Must not contain spaces
# - Must contain '.' after '@'
#
# Test cases:
# 1) Normal: "user@gmail.com" -> True, gmail.com
# 2) Edge case: "a@b.co" -> True, b.co
# 3) Error: "user@@mail.com" -> False

email_text = input("Enter email: ").strip()

if not email_text:
    print("Error: invalid input")
elif " " in email_text:
    print("Valid email: False")
elif email_text.count("@") != 1:
    print("Valid email: False")
else:
    at_index = email_text.find("@")
    domain_part = email_text[at_index + 1:]
    if "." not in domain_part:
        print("Valid email: False")
    else:
        print("Valid email: True")
        print(f"Domain: {domain_part}")


# --------------------------------------------------
# Problem 3: Palindrome checker (ignoring spaces and case)
# --------------------------------------------------
# Description:
# This program determines if a phrase is a palindrome.
# It ignores spaces and upper/lower case differences.
#
# Inputs:
# - phrase (string)
#
# Outputs:
# - Is palindrome: true/false
#
# Validation:
# - Input must not be empty
# - Cleaned phrase must have at least 3 characters
#
# Test cases:
# 1) Normal: "Jugar videojuegos" -> true
# 2) Edge case: "oso" -> true
# 3) Error: "  " -> Error

phrase = input("Enter phrase: ").strip()

if not phrase:
    print("Error: invalid input")
else:
    normalized_phrase = phrase.lower().replace(" ", "")
    if len(normalized_phrase) < 3:
        print("Error: invalid input")
    else:
        is_palindrome = normalized_phrase == normalized_phrase[::-1]
        print(f"Is palindrome: {is_palindrome}")


# --------------------------------------------------
# Problem 4: Sentence word statistics
# --------------------------------------------------
# Description:
# This program analyzes a sentence entered by the user
# and displays basic word statistics.
#
# Inputs:
# - sentence (string)
#
# Outputs:
# - Word count
# - First word
# - Last word
# - Shortest word
# - Longest word
#
# Validation:
# - Sentence must not be empty after strip()
# - Must contain at least one word
#
# Test cases:
# 1) Normal: "Python is very powerful"
# 2) Edge case: "Hello"
# 3) Error: "   "

sentence = input("Enter sentence: ").strip()

if not sentence:
    print("Error: invalid input")
else:
    words = sentence.split()
    if len(words) == 0:
        print("Error: invalid input")
    else:
        word_count = len(words)
        shortest_word = words[0]
        longest_word = words[0]
        for word in words:
            if len(word) < len(shortest_word):
                shortest_word = word
            if len(word) > len(longest_word):
                longest_word = word

        print(f"Word count: {word_count}")
        print(f"First word: {words[0]}")
        print(f"Last word: {words[-1]}")
        print(f"Shortest word: {shortest_word}")
        print(f"Longest word: {longest_word}")


# --------------------------------------------------
# Problem 5: Password strength classifier
# --------------------------------------------------
# Description:
# This program evaluates the strength of a password
# based on its length and character types.
#
# Inputs:
# - password_input (string)
#
# Outputs:
# - Password strength classification
#
# Validation:
# - Password must not be empty
# - Length must be checked
#
# Test cases:
# 1) Normal: "Abc123!@" -> strong
# 2) Edge case: "password1" -> medium
# 3) Error: "" -> Error

password_input = input("Enter password: ").strip()

if not password_input:
    print("Error: invalid input")
else:
    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False

    for char in password_input:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif not char.isalnum():
            has_symbol = True

    if len(password_input) < 8:
        strength = "weak"
    elif has_upper and has_lower and has_digit and has_symbol:
        strength = "strong"
    else:
        strength = "medium"

    print(f"Password strength: {strength}")


# --------------------------------------------------
# Problem 6: Product label formatter (fixed-width text)
# --------------------------------------------------
# Description:
# This program creates a product label with a fixed
# width of exactly 30 characters.
#
# Inputs:
# - product_name (string)
# - price_value (number or string)
#
# Outputs:
# - Label with exactly 30 characters
#
# Validation:
# - Product name must not be empty
# - Price must be a positive number
#
# Test cases:
# 1) Normal: "Mouse", 10 -> valid label
# 2) Edge case: "USB", 1
# 3) Error: "", -5

product_name = input("Enter product name: ").strip()
price_text = input("Enter price: ").strip()

if not product_name:
    print("Error: invalid input")
else:
    try:
        price_value = float(price_text)
        if price_value <= 0:
            print("Error: invalid input")
        else:
            base_label = f"Product: {product_name} | Price: ${price_value}"
            if len(base_label) > 30:
                final_label = base_label[:30]
            else:
                final_label = base_label.ljust(30)
            print(f"Label: '{final_label}'")
    except ValueError:
        print("Error: invalid input")
