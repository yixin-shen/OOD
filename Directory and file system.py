class File:
    def __init__(self, name, ftype, size):
        self.name = name
        self.ftype = ftype
        self.size = size

class Dicectory:
    def __init__(self, name):
        self.name = name
        self.children = {}

class Typefilter:
    def __init__(self, ftype):
        self.ftype = ftype
    
    def match(self, file):
        return file.ftype == self.ftype

class Sizefilter:
    def __init__(self, min_size=None, max_size=None):
        self.min_size = min_size
        self.max_size = max_size

    def match(self, file):
        if self.min_size <= file.size <= self.max_size:
            return True
        return False

class FileSystem:
    def __init__(self):
        self.root = Dicectory("/")
    def _get_parts(self, path):
        return [p for p in path.split("/") if p]
    def _get_node(self, path):
        if path == '/':
            return self.root
        
        parts = self._get_parts(path) #list
        curr = self.root

        for part in parts:
            if part not in curr.children:
                return None
            curr = curr.children[part]
        return curr
    def _get_parent_and_name(self, path):
        parts = self._get_parts(path) #list
        if not parts:
            return None, None
        name = parts[-1]
        parent_parts = parts[:-1]

        curr = self.root
        for part in parent_parts:
            if part not in curr.children:
                return None, None
            curr = curr.children[part]
        return curr, name

    def create_dir(self, path):
        parent, name = self._get_parent_and_name(path)

        if parent is None:
            return False
        if name in parent.children:
            print("Already created. No repeat create")
            return False
        parent.children[name] = Dicectory(name)
        return True

    def create_file(self, path, ftype, size):
        parent, name = self._get_parent_and_name(path)

        if parent is None:
            return False
        if name in parent.children:
            print("Already created. No repeat create")
            return False
        parent.children[name] = File(name, ftype, size)
        return True
    
    def delete(self, path):
        parent, name = self._get_parent_and_name(path)

        if parent is None:
            return False
        if name not in parent.children:
            print("Already delete. No repeat delete")
            return False
        del parent.children[name]
        return True

    def search(self, start_path, filters):
        start_node = self._get_node(start_path)

        if start_node is None:
            return []
        result = []

        def dfs(node, curr_path):
            if isinstance(node, File):
                for f in filters:
                    if not f.match(node):
                        return
                result.append(curr_path)
                return

            for child_name, child_node in node.children.items():
                if curr_path == "/":
                    next_path = "/" + child_name
                else:
                    next_path = curr_path + "/" + child_name
                dfs(child_node, next_path)


        
        dfs(start_node, start_path)
        return result

fs = FileSystem()

fs.create_dir("/docs")
fs.create_dir("/images")
fs.create_dir("/docs/work")

fs.create_file("/docs/a.pdf", "pdf", 100)
fs.create_file("/docs/b.txt", "txt", 50)
fs.create_file("/docs/work/c.pdf", "pdf", 300)
fs.create_file("/images/cat.png", "png", 80)

print(fs.search("/", [TypeFilter("pdf")]))
# ['/docs/a.pdf', '/docs/work/c.pdf']

print(fs.search("/", [SizeFilter(min_size=100)]))
# ['/docs/a.pdf', '/docs/work/c.pdf']

print(fs.search("/", [TypeFilter("pdf"), SizeFilter(min_size=200)]))
# ['/docs/work/c.pdf']

fs.delete("/docs/a.pdf")

print(fs.search("/", [TypeFilter("pdf")]))
# ['/docs/work/c.pdf']