class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]*len(temperatures)
        s = [] # stack
        for i in range(len(temperatures)):
            while s and temperatures[i] > temperatures[s[-1]]:
                prev = s.pop()
                diff = i - prev # to know the index of the number of days before the ith day is warmer
                result[prev] = diff
            s.append(i)
        return result