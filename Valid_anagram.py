class Solution:
    # Define a method that takes two strings (s and t) and returns a boolean (True or False)
    def isAnagram(self, s: str, t: str) -> bool:
        
        # Step 1: Quick length check.
        # Anagrams must have the exact same number of characters. 
        # If the lengths differ, they cannot be anagrams, so exit early.
        if len(s) != len(t):
            return False 
        
        # Step 2: Initialize two empty dictionaries (hash maps) to store character counts.
        # Keys will be the characters, and values will be how many times each character appears.
        countS, countT = {}, {}  
        
        # Step 3: Loop through both strings simultaneously using their index 'i'.
        # (We know len(s) == len(t) from Step 1, so using len(s) works safely for both).
        for i in range(len(s)):
            
            # Count characters for string 's':
            # countS.get(s[i], 0) looks up the current count of character s[i].
            # If s[i] isn't in the dictionary yet, .get() returns 0 instead of throwing an error.
            # We then add 1 to that count and update the dictionary.
            countS[s[i]] = 1 + countS.get(s[i], 0)
            
            # Do the exact same counting process for the character at index 'i' in string 't'.
            countT[t[i]] = 1 + countT.get(t[i], 0)
            
        # Step 4: Compare the two frequency maps.
        # Loop through every unique character (key) recorded in countS.
        for c in countS:
            
            # Check if the count of character 'c' in string 's' matches its count in string 't'.
            # We use countT.get(c, 0) in case character 'c' doesn't exist in string 't' at all (returning 0).
            if countS[c] != countT.get(c, 0):
                # If any character's frequency doesn't match, they are not anagrams.
                return False 
                
        # Step 5: If the loop finishes without finding any mismatches, both strings have 
        # the exact same characters in the exact same quantities.
        return True
