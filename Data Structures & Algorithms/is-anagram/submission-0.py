class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #create hashmap 
        mp = {}
        # check if array is empty
        
        #increment element count of string 1

        for i in s :
            mp[i] = mp.get(i,0) + 1
        for i in t :
            
            mp[i] = mp.get(i,0) - 1
            if mp[i] == 0 :
                mp.pop(i)

        if len(mp) != 0 :
            return False
        return True
        
        