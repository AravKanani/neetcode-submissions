class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")" : "(", "}": "{" , "]" : "["}
        valid = []
        for letter in s:
            if letter in pairs:
                if not valid or valid[-1] != pairs[letter]:
                    return False
                valid.pop()
            else:
                valid.append(letter)
        return not valid
        