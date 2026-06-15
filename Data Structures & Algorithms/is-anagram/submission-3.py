class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        char_dict = {}
        for char in s:
            char_dict[char] = char_dict.get(char, 0) + 1
        for char in t:
            if char_dict.get(char, 0) == 0:
                return False
            char_dict[char] = char_dict.get(char, 0) - 1
        for v in char_dict.values():
            if v != 0:
                return False

        return True