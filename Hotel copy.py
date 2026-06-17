class File:
    def __init__(self, name, path, ftype, size):
        self.name = name
        self.path = path
        self.ftype = ftype
        self.size = size
    
class TrieNode:
    def __init__(self):
        self.children = {}
        self.files = []

class TypeFilter:
    def __init__(self, ftype):
        self.ftype = ftype
    
    def match(self,file):
        return file.ftype == self.ftype

class SizeFilter:
    def __init__(self, minSize, maxSize):
        self.minSize = minSize
        self.maxSize = maxSize

    def match(self, file):
        return self.minSize <= file.size <= self.maxSize

class SearchEngine:
    def __init__(self):
        self.root = TrieNode()
    
    def add_file(self, file):
        curr = self.root
        for ch in file.name:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
            curr.files.append(file)
    
    def search(self, prefix, filters):
        curr = self.root
        for ch in prefix:
            if ch not in curr.children:
                return []
            curr =  curr.children[ch]
        file = curr.files
        res = []
        for f in file:
            check = True
            if f.match(filters) and f.match(filters):
                res.append(f)
        return res

    

