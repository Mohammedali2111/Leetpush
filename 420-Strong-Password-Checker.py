class Solution:
    def strongPasswordChecker(self, password):
        n = len(password)
        missing = 3
        if any(c.islower() for c in password):
            missing -= 1
        if any(c.isupper() for c in password):
            missing -= 1
        if any(c.isdigit() for c in password):
            missing -= 1

        change = 0
        i = 2
        while i < n:
            if password[i] == password[i - 1] == password[i - 2]:
                length = 2
                while i < n and password[i] == password[i - 1]:
                    length += 1
                    i += 1
                change += length // 3
            else:
                i += 1

        if n < 6:
            return max(missing, 6 - n)
        elif n <= 20:
            return max(missing, change)
        else:
            delete = n - 20
            return delete + max(missing, change)