class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        shared = defaultdict(list)
        for i in strs:
            sortedI = "".join(sorted(i))
            shared[sortedI].append(i)
        return list(shared.values())