from collections import Counter

class Solution:
    def numRabbits(self, answers):
        total = 0
        for a, count in Counter(answers).items():
            size = a + 1
            groups = (count + a) // size      
            total += groups * size
        return total