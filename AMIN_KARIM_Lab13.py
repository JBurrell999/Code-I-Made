def contacts(queries):
    class TrieNode:
        def __init__(self):
            self.children = {}
            self.count = 0

    class Trie:
        def __init__(self):
            self.root = TrieNode()

        def add(self, name):
            node = self.root
            for char in name:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
                node.count += 1

        def find(self, partial):
            node = self.root
            for char in partial:
                if char not in node.children:
                    return 0
                node = node.children[char]
            return node.count

    trie = Trie()
    results = []

    for operation, value in queries:
        if operation == "add":
            trie.add(value)
        elif operation == "find":
            results.append(trie.find(value))

    return results
