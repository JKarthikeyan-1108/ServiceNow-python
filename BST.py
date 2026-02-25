class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert a key
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, root, key):
        
        if root is None:
            return Node(key)

        if key < root.key:
            root.left = self._insert(root.left, key)

        elif key > root.key:
            root.right = self._insert(root.right, key)
        return root

    # Search a key
    def search(self, key):
        return self._search(self.root, key)

    def _search(self, root, key):

        if root is None or root.key == key:
            return root

        if key < root.key:
            return self._search(root.left, key)
        return self._search(root.right, key)


    #delete a key
    def _delete(self,root,key):
        if root is None:
            return root

        if key < root.key:
            root.left = self._delete(root.left,key)

        elif key > root.key:
            root.right = self._delete(root.right,key)

        else:
            if root.left is None and root.right is None :
                return None

        elif root.left is None:
            return root.right

        elif root.right is None:
           return root.left

        temp= self._min_value_node(root.right)
        root.key = successor.key
        root.right = self._delete(root.right, successor.key)

        return root

        def _min_value_node(self, node):
            current = node
            while current.left is not None:
                current = current.left
        return current

        
         ### perorder (ROOT --> LEFT ---> RIGHT )
    
        def preorder(self,root):
            if root:
                print(root.key,end=" ")
                self.preorder(root.left)
                self.preorder(root.right)

        ###inorder (LEFT ---> ROOT ----> RIGHT)
        def inorder(self,root):
            if root:
                self.inorder(root.left)
                print(root.key,end = " ")
                self.inorder(root.right)

        ###postoder (LEFT ---> RIGHT ---> ROOT)
        def postorder(self,root):
            if root:
                self.postorder(root.left)
                self.postorder(root.right)
                print(root.key,end = " ")



        def level_order_rec(self,root,level,res):
            if root is None:
                return

            if len(res) <= level:
                res.append([])
            res[level].append(root.key)

            self.level_order_rec(root.left,level + 1,res)
                
obj = BST()
obj.insert(10)
obj.insert(20)
obj.insert(30)
obj.insert(40)
