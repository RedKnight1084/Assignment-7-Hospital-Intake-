class DoctorNode:
    def __init__(self, value):
        self.value = value
        self.name = value
        self.left = None
        self.right = None

class DoctorTree:
    def __init__(self):
        self.root = None

    #Prints whatever is in tree structure
    def print_tree(self, node=None, level=0):
        if node is None:
            if level == 0:
                node = self.root
                if node is None:
                    print("No Doctor found. Please add a doctor first.")
                    return
            else:
                return

        indent = "    " * level
        print(f"{indent}- {node.name}")

        #Recursive cases
        self.print_tree(node.left, level + 1)
        self.print_tree(node.right, level + 1)

    def insert(self, head_doctor, doctor_name, side, current_node=None):
        #If nothing is in tree
        if self.root is None:
            print("No Doctor found. Please add a doctor first.")
            return False

        if current_node is None:
            current_node = self.root

        #If this is requested head doctor, add to selected side
        if current_node.name == head_doctor:
            if side == "left" and current_node.left is None:
                current_node.left = DoctorNode(doctor_name)
                return True
            if side == "right" and current_node.right is None:
                current_node.right = DoctorNode(doctor_name)
                return True
            return False

        #Search subtrees for head doctor
        if current_node.left:
            if self.insert(head_doctor, doctor_name, side, current_node.left):
                return True
        if current_node.right:
            if self.insert(head_doctor, doctor_name, side, current_node.right):
                return True

        return False
    
    def preorder(self, node):
        if node is None: # Base case, we've reached a leaf
            return []
        result = [node.value]
        # Recursive cases to append list 
        result += self.preorder(node.left)
        result += self.preorder(node.right)
        # Return the result
        return result
    
    def inorder(self, node):
        if node is None: # Base case, we've reached a leaf
            return []
        result = []
        result += self.inorder(node.left)
        result.append(node.value)
        result += self.inorder(node.right)

        return result
    
    def postorder(self, node):
        if node is None: # Base case, we've reached a leaf
            return []
        result = []
        result += self.postorder(node.left)
        result += self.postorder(node.right)
        result.append(node.value)

        return result

#Nodes for tree structure
root = DoctorNode("Head Doctor")
doctor = DoctorNode("Doctor")
side = DoctorNode("Doctor subordinate")

#tree hierarchy
root.left = doctor
root.right = doctor
side.left = doctor
side.right = doctor

tree = DoctorTree()
tree.root = DoctorNode("Dr. Croft")

tree.insert("Dr. Croft", "Dr. Goldsmith", "right") 
tree.insert("Dr. Croft", "Dr. Phan", "left")
tree.insert("Dr. Phan", "Dr. Carson", "right") 
tree.insert("Dr. Phan", "Dr. Morgan", "left")

tree.print_tree()

#Different orders
print(tree.preorder(tree.root))
print(tree.inorder(tree.root))
print(tree.postorder(tree.root))