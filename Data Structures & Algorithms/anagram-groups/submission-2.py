class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for s in strs:
            sortstring = ''.join(sorted(s))
            if sortstring in map:
                map[sortstring].append(s)
            else:
                map[sortstring] = [s]
        return list(map.values())
        
