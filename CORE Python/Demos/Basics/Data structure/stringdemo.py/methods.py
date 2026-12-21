str = "Firstbit"

str.capitalize() # Capital Only first letter of string(not all words). Remaining in small - Firstbit

str.count("i") # Returns count of given char, If not present give, 0 - 2

str.endswith("it") # Returns True if string ends with given char, casesensitive. - True

str.find("i")  #Return index of given char. If not present -1. Depends on first char. - 1

str.index("r") #Return index of given char. If not present gives ValueError - 2

str.isalnum() # Return True if there is no special symbol, otherwise False - True

str.isalpha() # Return True if all char are alphabets, otherwise False - True

str.isdigit() #Return True if all char are numbers, otherwise False - False

str.islower() #Return True if all char are in lowercase, otherwise False - False

str.isspace() # Return True if all string is space, otherwise False - False

str.isupper() # Return True if all char are in uppercase, otherwise False - False

",".join(["a", "b", "c"]) # Return new string with using ,(comma) join given iterables(list) - a,b,c

str.lower() # Return new str in all characters in lowercase - firstbit

str.replace("it", "yte") # Return new str with replacing old chars with new chars - FirstByte

str.split("i") # Return list with ele, string separated by given char - [‘F’, ‘rstB’, ‘t’]

str.startswith("fi") # Return True if string start with given char/string - True

str.strip() #Return new str with removing starting & ending spaces - FirstBit

str.swapcase() # Return new str with changing case of all letter - fIRSTbIT

str.title() # Return new str with uppercase only first letter of all word - Firstbit

str.upper() #Return new str with all string in uppercase - FIRSTBIT

#str() # Used to convert given data in string fromat -

#chr() # Return ASCII Char of given number

#ord() # Return order (ASCII number) of given char

print(str)

