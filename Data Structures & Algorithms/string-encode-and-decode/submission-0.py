class Solution:

    def encode(self, strs: List[str]) -> str:
        out = ""
        for s in strs:
            out+= f"{len(s)}#{s}"
        return out

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j]) 
            # so this goes and takes only length of the string lol that's why I was confused I'm just stoopid
            start = j + 1
            end = start + length
            result.append(s[start:end])
            i = end
        return result

# Okay so this is the approach:

# Encoding: We encode with the length of string followed by # and then the String itself, so the list of strings gets encoded into a long ass string with everything in it.
# Eg: Input = ["Shlok","Hi"]
# Encoded Input = "5#Shlok2#Hi"

# Decoding: We take two pointers i and j in a loop till length of string (encoded input string), then we run i to read the length of string, then we skip over hash and then add a new string to the list of strings after reading it from the encoded string based on the length we get from the value before the hash, j will note down the length of string and we will use that to get the correct length. Then j will reset accordingly for the next iteration of the loop.

# Okay so claude says give j a different job such that i and j point the the beginning and char after ending of the required string respectively, so we would only need to output the characters between i and j, SMART.