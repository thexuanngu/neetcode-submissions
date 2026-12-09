class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0] # assume the first one is the longest prefix to begin
        if len(strs) == 1: return prefix
        for word in strs[1:]:
            if word: # i.e., not an empty string
                i = 0
                while i < len(word) and i < len(prefix):
                    if prefix[i] != word[i]:
                        break
                    else:
                        i += 1
                prefix = word[:i]
                if len(prefix) == 0: break
            else:
                prefix = ""
                break
        return prefix
            