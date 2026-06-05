
# task 3.1
string = input("Enter a string: ")
# task 3.2
print("number of characters:", len(string))

vowel_count = 0
vowels = "aeiouAEIOU"

for char in string:
    if char in vowels:
        vowel_count += 1
print("number of vowels:", vowel_count)

# task 3.3

# The core palindrome command
is_palindrome = string.lower() == string.lower()[::-1]
if is_palindrome:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")


