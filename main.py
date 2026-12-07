class Node:
  #Creates the node class used for patient records.
  #Each patient has their records in a linked list.
  #Only the head node of each patient list has left and right links, pointing to other patients.
  def __init__(self, data=None):
    self.data = data
    self.link = None
    self.left = None
    self.right = None
  def addRecord(self, newNode):
    #appends a node directly after the list head.
    newNode.link = self.link
    self.link = newNode
    #Allows you to set all the data in a record, as a dictionary
  def new(self, name, dob=None, dr=None, visit_date=None, visit_reason=None, notes=None):
    self.data = {
      "name" : name,
      "date of birth" : dob,
      "physician" : dr,
      "date of visit" : visit_date,
      "reason for visit" : visit_reason,
      "doctor's notes" : notes,
    }
  #displays the data for one record
  def display(self):
    for key, value in self.data.items():
      print(key, ':', value)
    print()
  #recursively displays each record, starting from chosen head
  def displayAll(self):
    self.display()
    if self.link:
      self.link.displayAll()
    

class Tree:
  #Creates the BST class that stores all the patients
  def __init__(self):
    self.root = None
  def insert(self, node):
    self.root = self._recursive(self.root, node)
  #Recursively defines node insertion
  def _recursive(self, current, node):
    if current is None:
      return node
    if node.data["name"] < current.data["name"]:
      current.left = self._recursive(current.left, node)
    elif node.data["name"] > current.data["name"]:
      current.right = self._recursive(current.right, node)
    return current
  #searches for a patient by name
  def search(self, name):
    target, parent = self._search(self.root, name, last=None)
    return target
  def _search(self, current, name, last):
    if current is None:
      return False
    if name == current.data["name"]:
      return current, last
    last = current
    if name < current.data["name"]:
      return self._search(current.left, name, last)
    return self._search(current.right, name, last)
  #the mechanics of search are used to allow deletion
  def delete(self, name):
    last = None
    target, parent = self._search(self.root, name, last)
    if target.data["name"] < parent.data["name"]:
      parent.left = target.left
    else:
      parent.right = target.right
    #finds a patient and uses the .addRecord method of that node
  def addRecord(self, name, node):
    patient = self.search(name)
    patient.addRecord(node)

#Creates a node with a new patient and inserts it in Tree
def NewPatient(tree, name, data=None):
  patient = Node()
  if data:
    patient.new(data)
  else:
    patient.new(name)
  tree.insert(patient)
#Creates a new record for an existing patient in the Tree
def NewRecord(tree, name, data):
  record = Node(data)
  tree.addRecord(name, record)


#Tests were run to confirm that patients and records are inserted and accessed correctly.
T = Tree()
NewPatient(T, "Bob")
NewPatient(T, "Carol")
NewPatient(T, "Alice")
NewRecord(T, "Carol", {'name': 'Carol', 'date of birth': '2002-04-15', 'physician': 'Smith-Lowe', 'date of visit': '2026-11-15', 'reason for visit': 'Ear Infection', "doctor's notes": '30 day course of antibiotics was prescribed'})

print(T.search("Bob").left.data, '\n')
print(T.search("Carol").displayAll())
T.delete("Alice")
print(T.search("Bob").left)
