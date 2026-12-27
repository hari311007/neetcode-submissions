class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result=defaultdict(list)#here it creates a empty list for all possible of key values
        for i in strs:
            count=[0]*26
            for c in i:
                count[ord(c)-ord("a")]+=1 #this is list
            result[tuple(count)].append(i) # a key cannot be a list so it has to be converted to tuple
        return list(result.values())



        