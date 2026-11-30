class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        letter_count_magazine = Counter(magazine) #counts of all the letters
        for letter in ransomNote:
            if not letter_count_magazine[letter]:
                return False
            else:
                letter_count_magazine[letter]-=1
        return True
