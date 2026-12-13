class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        check which one is anagram of each other 
        """

        def get_code(string: str) -> str:
            freq = [0 for i in range(26)]

            for char in string:
                freq[ord(char) -  ord('a')] += 1

            return str(freq)

        res = defaultdict(list)


        for string in strs:
            code = get_code(string)
            res[code].append(string)


        return list(res.values())