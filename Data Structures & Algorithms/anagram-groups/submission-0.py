class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram = {}
        for st in strs:
            count = [0] * 26 
            for char in st:
                index = ord(char) - ord('a')
                count[index] += 1
            key = tuple(count)
            if key in anagram:
                anagram[key].append(st)
            else:
                anagram[key] = [st] 
        
        output = []
        for key in anagram:
            output.append(anagram[key]) 
        return output
            