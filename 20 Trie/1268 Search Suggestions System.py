class TrieNode:
    def __init__(self):
        self.children = {}
        self.products = []
class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        products.sort()
        root=TrieNode()

        for product in products: 
            node=root

            for letter in product:
                if letter not in node.children:
                    node.children[letter]=TrieNode()
                node=node.children[letter]
                if len(node.products)<3:
                    node.products.append(product)
        result=[]
        node=root

        for letter in searchWord:
            if node and letter in node.children:
                node=node.children[letter]
                result.append(node.products)
            else:
                node=None
                result.append([])
        return result 