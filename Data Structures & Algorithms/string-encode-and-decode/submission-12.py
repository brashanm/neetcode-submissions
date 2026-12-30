class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for word in strs:
            length = len(word)
            encoded_string += str(length) + "#" + word
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        current = 0
        string_length = len(s)
        while current < string_length:
            after = current
            while s[after] != "#":
                after += 1

            length = int(s[current: after])
            current = after + 1
            word = s[current: current + length]
            decoded_strs.append(word)
            current += length
        return decoded_strs

