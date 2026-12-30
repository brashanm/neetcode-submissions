class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        result = []

        dictionary = {
            2: ["a", "b", "c"],
            3: ["d", "e", "f"],
            4: ["g", "h", "i"],
            5: ["j", "k", "l"],
            6: ["m", "n", "o"],
            7: ["p", "q", "r", "s"],
            8: ["t", "u", "v"],
            9: ["w", "x", "y", "z"],
        }

        def backtrack(subset, index):
            if len(subset) == len(digits):
                result.append(subset)
                return
            
            if index >= len(digits):
                return
            
            for letter in dictionary[int(digits[index])]:
                backtrack(subset + letter, index + 1)
        
        if digits:
            backtrack("", 0)

        return result