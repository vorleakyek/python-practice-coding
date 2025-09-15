# Write a Python function to check if two strings are anagrams of each other.
# Example: "listen" and "silent" → True

# Improved version using Counter to to count hashable objects—like
# characters in a string, items in a list, or even keys in a dictionary.

from collections import Counter

def is_anagrams(s1, s2):
    s1.replace(" ","").lower()
    s2.replace(" ","").lower()
    return Counter(s1) == Counter(s2 )


print(is_anagrams("listen","silent"))


#old version
# def is_anagrams(s1, s2):
#     s1_length = len(s1)
#     s2_length = len(s2)
#
#     if s1_length != s2_length:
#         return False
#
#     s1_sorted = sorted(s1)
#     s2_sorted = sorted(s2)
#
#     for i in range(s1_length):
#         if s1_sorted[i] != s2_sorted[i]:
#             return False
#
#     return True
