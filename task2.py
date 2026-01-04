from trie import Trie

class Homework(Trie):
    def count_words_with_suffix(self, pattern: str) -> int:
        """Підрахунок кількості слів, що закінчуються на заданий суфікс"""
        def collect_words(node, prefix):
            """Рекурсивно збирає всі слова з дерева"""
            words = []
            if node.value is not None:
                words.append(prefix)
            
            for char, child in node.children.items():
                words.extend(collect_words(child, prefix + char))
            
            return words
        
        all_words = collect_words(self.root, "")
        count = 0
        for word in all_words:
            if word.endswith(pattern):
                count += 1
        
        return count
    
    def has_prefix(self, prefix: str) -> bool:
        """Перевірка наявності слів із заданим префіксом"""
        node = self.root
        
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        
        return True

if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)
    
    assert trie.count_words_with_suffix("e") == 1  # apple
    assert trie.count_words_with_suffix("ion") == 1  # application
    assert trie.count_words_with_suffix("a") == 1  # banana
    assert trie.count_words_with_suffix("at") == 1  # cat
    
    assert trie.has_prefix("app") == True  # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True  # banana
    assert trie.has_prefix("ca") == True  # cat
    
    print("✓ Всі тести пройдено успішно!")