class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        wordMap = defaultdict(list)

        for s in strs:
            key = [0] * 26
            letterCount = Counter(s)
            for c, n in letterCount.items():
                key[ord(c) - ord('a')] = n

            wordMap[tuple(key)].append(s)

        return [words for words in wordMap.values()]