class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        wordMap = defaultdict(list)
        for s in strs:
            charCounter = [0] * 26
            for c, count in Counter(s).items():
                charCounter[ord(c) - ord('a')] = count
            wordMap[tuple(charCounter)].append(s)

        return [lists for lists in wordMap.values()]