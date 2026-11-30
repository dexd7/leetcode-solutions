class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        #string = "dog cat cat dog" pattern = "abba": output = True
        #dog maps to a, a maps to dog.
        #b maps to cat, cat maps to b
        ch_to_word = {}
        word_to_ch = {}
        pointer = 0
        for word in s.split(' '):
            if (pointer==len(pattern) or (pattern[pointer] in ch_to_word and ch_to_word[pattern[pointer]] != word) or
            (word in word_to_ch and word_to_ch[word] != pattern[pointer])):
                return False
            ch_to_word[pattern[pointer]] = word
            word_to_ch[word] = pattern[pointer]
            pointer+=1
        return pointer==len(pattern) # to make sure obtained pattern is exactly patterns length or else pattern might be bigger than the word and we still return true.
        
