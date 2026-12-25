class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for word in strs:
            encoded_string += str(len(word)) + "#" + word
        return encoded_string

    def decode(self, s: str) -> List[str]:
        res = []

        i,j=0,0
        while i < len(s)-1:
            while(j < len(s)):
                if s[j] == "#":
                    break
                j += 1
            length = int(s[i:j])

            start = j + 1
            end = start + length
            print(s[start:end])
            res.append(s[start:end])
            i = end
            j = end
        return res