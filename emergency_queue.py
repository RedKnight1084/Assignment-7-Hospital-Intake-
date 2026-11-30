class PatientClass:
    def __init__(self, name, urgency):
        self.name = name
        self.urgency = urgency

class MinHeap:
  def __init__(self):
    self.data = []

  def print_heap(self):
    print("\nCurrent Queue:")
    for task in self.data:
      print(f"- {task.name} ({task.urgency})")
      
  def heapify_up(self, index):
    while index > 0:
      #Get parent index for current child index
      parent_index = (index - 1) // 2
      current_task = self.data[index] 
      parent_task = self.data[parent_index]
      #Check if current priority value is smaller than parent. If so, we need to move it up list. If not, stop
      if current_task.urgency < parent_task.urgency:
        #Swap items position in list
        self.data[index], self.data[parent_index] = self.data[parent_index], self.data[index]

        #Move up heap
        index = parent_index
      else: 
        break
	
  def insert(self, task):
    self.data.append(task) #Step 1: Add item to end
    self.heapify_up(len(self.data) - 1) #Step 2: Call heapify_up starting at end of list where value was added.

  def heapify_down(self, index):
    #Calculate index of left and right child
    left = 2 * index + 1
    right = 2 * index + 2
    smallest = index  #Assume current index has smallest priority

    #Check if left child exists and has smaller priority than current smallest
    if left < len(self.data) and self.data[left].urgency < self.data[smallest].urgency:
      smallest = left

    #Check if right child exists and has smaller priority than current smallest
    if right < len(self.data) and self.data[right].urgency < self.data[smallest].urgency:
      smallest = right

    #If smallest is not current index, swap and continue
    if smallest != index:
      self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
      self.heapify_down(smallest)

  def peek(self):
    if not self.data:
      return None
    return self.data[0]

  def remove_min(self):
    if not self.data:
      return None

    if len(self.data) == 1:
      return self.data.pop()

    min_value = self.data[0]
    self.data[0] = self.data.pop()
    self.heapify_down(0)
    return min_value

#Test patient
p1 = PatientClass("Riley", 2)
print(p1.name)
print(p1.urgency)

#Test min heap
heap = MinHeap()
heap.insert(PatientClass("Jordan", 3))
heap.insert(PatientClass("Taylor", 1))
heap.insert(PatientClass("Avery", 5))
heap.print_heap()

#Test peeking next patient in heap
next_up = heap.peek()
print(next_up.name, next_up.urgency)

#Test removing minimum patient from heap
served = heap.remove_min()
print(served.name)
heap.print_heap()

'''
A tree is appropriate for the doctor structure because it represents the hierarchical relationships between doctors and their subordinates. By using a tree, one can easily visualize and manage the chain of command within the hospital. Given this structure, it becomes straightforward to implement operations such as adding new doctors, removing doctors, and searching for specific doctors within the hierarchy.
A software engineer might use preorder, inorder, or postorder traversals to navigate and process the doctor hierarchy. A preorder traversal, for example, would visit the root doctor first, followed by the left and right subordinates, which can be useful for generating reports or performing administrative tasks. An inorder traversal would visit the left subordinates first, then the root, and finally the right subordinates, which can be useful for creating sorted lists of doctors. A postorder traversal would visit the left and right subordinates first, followed by the root, which can be useful for deleting the tree or performing operations that require processing children before the parent.
Heaps help simulate real-time systems like emergency intake by ensuring that the most urgent patients are processed first. A min-heap, in particular, allows for efficient retrieval of the patient with the highest urgency, making it ideal for managing patient queues in a hospital setting. Efficient heap operations, such as insertion and removal of the minimum element, ensure that the system can handle dynamic changes in patient priorities without significant performance degradation.
'''