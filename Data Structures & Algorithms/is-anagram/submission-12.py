class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        first = Counter(s)
        Second = Counter(t)

        for val, count in first.items():
            if val not in Second:
                return False

            if Second[val] != count:
                return False


        return True
        