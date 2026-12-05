class TrieNode:
    def __init__(self):
        self.children: dict[str, TrieNode] = defaultdict(TrieNode)
        self.isEnd: bool = False

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()
        print('hello')

    def insert(self, word: str) -> None:
        node = self.root
        for c in word:
            # confirm it exists or populate it
            node.children[c] = node.children.get(c, TrieNode())
            node = node.children[c]
        node.isEnd = True

    def search(self, word: str) -> bool:
        node = self.root
        for c in word:
            if c not in node.children:
                return False
            node = node.children[c]
        return node.isEnd

        

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for c in prefix:
            if c not in node.children:
                return False
            node = node.children[c]
        return True
        