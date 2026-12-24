class Solution:

    """
    Hello 
    1#H 1#e 2#l 100#o

    go throught each character
        keep track of the count
        if its diff than previous char
            add count to res
            add the hash
            add the prev char
        else
            keep counting


    """
    def encode(self, strs: List[str]) -> str:
        res = []
        count = 0
        for s in strs:
            res.append(str(len(s)) + '#' + s)

        return "".join(res)


    def decode(self, s: str) -> List[str]:
        res = []
        digit = 0
        i = 0
        while i < len(s):
            j = i
            digit = 0
            while s[j].isdigit():
                digit = digit * 10 + int(s[j])
                j += 1
            res.append(s[j + 1: j + digit + 1])
            i = j + digit + 1


        return res
