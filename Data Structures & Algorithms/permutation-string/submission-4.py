class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1)>len(s2):
            return False
        hash_map1=collections.defaultdict(int)
        hash_map2=collections.defaultdict(int)
        for i in range(len(s1)):  #calculates the first window
            hash_map1[s1[i]]+=1
            hash_map2[s2[i]]+=1
        if hash_map1==hash_map2:
            return True
        left=0
        for right in range(len(s1),len(s2)):
            hash_map2[s2[right]]+=1
            hash_map2[s2[left]]-=1
            if  hash_map2[s2[left]]==0:
                del hash_map2[s2[left]]
            left+=1
            if hash_map2==hash_map1:
                return  True
        return False
