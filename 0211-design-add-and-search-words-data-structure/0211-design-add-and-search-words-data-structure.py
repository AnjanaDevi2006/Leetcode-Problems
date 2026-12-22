class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.is_end = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr_position = self.root
        for ch in word:
            index = ord(ch) - ord("a")
            if curr_position.children[index] is None:
                curr_position.children[index] = TrieNode()
            curr_position = curr_position.children[index]
        curr_position.is_end = True

    def search(self, word: str) -> bool:
        n = len(word)

        def check(curr_position, i):
            if i == n:
                return curr_position.is_end

            if word[i] == ".":
                for j in range(26):
                    if curr_position.children[j] is not None:
                        if check(curr_position.children[j], i + 1):
                            return True
            else:
                index = ord(word[i]) - ord("a")
                if curr_position.children[index] is not None:
                    if check(curr_position.children[index], i + 1):
                        return True
            return False

        return check(self.root, 0)