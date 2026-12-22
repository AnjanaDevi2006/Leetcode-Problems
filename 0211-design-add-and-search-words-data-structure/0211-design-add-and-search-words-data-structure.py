
class TrieNode:
    def __init__(self, val=None):
        self.val = val
        self.children = {}
        self.end_of_word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        root = self.root
        for letter in word:
            if letter not in root.children:
                root.children[letter] = TrieNode(letter) 
            root = root.children[letter]
        root.end_of_word = True

    def search(self, word: str) -> bool:
        root = self.root
        def dfs(i, curr):
            if i == len(word):
                return curr.end_of_word 
            letter = word[i]
            if letter == ".":
                for child in curr.children.values():
                    if dfs(i+1, child):
                        return True
            if letter not in curr.children:
                return False
            else:
                return dfs(i+1, curr.children[letter])
            return False

        return dfs(0, root)


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)