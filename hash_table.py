class Contact:
    def __init__(self, name, number):
        self.name = name 
        self.number = number 
    def __str__(self):
        return f"({self.name}, {self.number})"
    
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

contact_1 = Contact("Riley", "123-456-7890")
node_1 = Node(contact_1.name, contact_1)
print(node_1.key) 
print(node_1.value) 
print(node_1.next)

class HashTable:
    def __init__(self, size):
        self.size = size
        self.data = [None]* size
    def hash_functions(self, key):
        total = 0
        for char in key:
            total += ord(char)
        return total % self.size
    def insert(self, key, value):
        index = self.hash_functions(key)

        current =  self.data[index] 
    
        if self.data[index] is None:
            self.data[index] = Node(key, value)
            return

        while current: 
            if current.key == key: 
                current.value = value
                return

            if current.next is None: 
                break  
        
            current = current.next
            
        current.next = Node(key, value)

    def search (self, key):
        index = self.hash_functions(key)
        current = self.data[index]

        while current:
            if current.key == key:
                return current.value
        current = current.next
        
        return None
    def print_table(self):
        print("\nCurrent Names")
        for index, node in enumerate (self.data):
            items = []
            
            current = node
            while current:
                items.append(f"{current.key}: {current.value}")
                current = current.next 
            if items:
                print(f"Index {index} :[{ ', '.join(items)}] ")
            else:
                print (f"Index {index}: Empty")
table = HashTable(10)
table.insert("John", "909-876-1234")
table.insert("Rebecca", "111-555-0002")
table.insert("Amy", "111-222-3333") 
table.insert("May", "222-333-1111") 
table.insert("Rebecca", "999-444-9999")
table.print_table()

"""

Why is a hash table the right structure for fast lookups?
The hash table is the right structure for fast lookups because instead of looping through the entire index it converts the key into a location 
which in turn is able to bring the user to the data that is being requested in a faster amount of time. If there is a larger amount of data in 
the system, it does not affect the speed of the hash table whereas list and a tree are affected speed wise based on the amount of data. 

How did you handle collisions?
For the collision of Amy and May they were combined into the same location. With them having the same keys, it does not delete either presence 
of the two instead it just combines their locations. 

When might an engineer choose a hash table over a list or tree?
An engineer might choose a hash table over a list or a tree when time is of the essence and the efficiency of having the code work is important.
If a lot of data is being implemented into a system, a hash table is the way to go. While a list and a tree can implement a decent amount of 
data, it slows the systems down. A hash table can look through the data much faster and has more space. A hash table also allows for unique keys
to be implemented into a system clearly. 

"""