class File:
    def __init__(self, name, content = ""):
        self.name = name
        self.content = content

class Directory:
    def __init__(self, name):
        self.name = name
        self.children = {}

class FileSystem:
    def __init__(self):
        self.root = Directory('/')
    
    def _get_part(self, path):
        return [p for p in path.split("/") if p]
    
    def _get_node(self, path): 
        curr = self.root
        parts = self._get_part(path)
        for part in parts:
            curr = curr.children[part]
        return curr

    def mkdir(self, path):
        curr = self.root
        parts = self._get_part(path)
        
        for part in parts:
            if part not in curr.children:
                curr.children[part] = Directory(part)
            curr = curr.children[part]
    
    def ls(self, path):
        node = self._get_node(path)
        parts = self._get_part(path)

        if isinstance(node, File):
            return [node.name]
        return sorted(node.children.keys())

    def addContentToFile(self, filepath, content):
        parts = self._get_part(filepath)
        filename = parts[-1]
        path = parts[:-1]

        curr = self.root
        for part in path:
            if part not in curr.children:
                curr.children[part] = Directory(part)
            curr = curr.children[part] 
        if filename not in curr.children:
            curr.children[filename] = File(filename, "")
        curr.children[filename].content += content
        return True


    def readContentFromFile(self, filepath):
        parts = self._get_part(filepath)
        filename = parts[-1]
        path = parts[:-1]
        curr = self.root
        for part in path:
            if part not in curr.children:
                print("file not exist")
                return None
            curr = curr.children[part] 
        return curr.children[filename].content

