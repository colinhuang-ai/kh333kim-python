# question 2




# Step 1: regex ^ begin char in A-Y a-y, 4 char. digit 2-8, 6 digit, any char till end of string. $ end of string
# It should use a regular expression to verify if the string
# begins with the following:
# • Four English letters from A to Y (so, excluding Z) using any letter case.
# • After the four letters, it has 6 digits between 2 and 8 inclusive.
# Some . any, * zero or more, ? zero or 1
print("------------------")   
regex = r"^[A-Ya-y]{4}[2-8]{6}"

# write an function valid_id that check string with regex and return True if it matches, False otherwise
import re
    
def valid_id(input_string):
    # Step 2: use re.match to check if the string matches the regex
    return bool(re.match(regex, input_string))

# test the function with a sample input
print(valid_id("ABCD234567"))  # Should return True
print(valid_id("abcd823456"))  # Should return True
print(valid_id("ABcd82345698ZZ"))  # Should return True
print(valid_id("ABCZ234567"))  # Should return False (Z is not allowed)
print(valid_id("ABCD123456"))  # Should return False (1 is not between 2 and 8)
print(valid_id("ABCDD2345678"))  # Should return False (number char > 5 )

