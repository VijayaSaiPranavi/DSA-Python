
# Reverse a Singly Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert node at the end
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node

    # Display linked list
    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")

    # Reverse linked list
    def reverse(self):
        previous = None
        current = self.head

        while current:
            next_node = current.next

            current.next = previous

            previous = current
            current = next_node

        self.head = previous


# Main Program
ll = LinkedList()

ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(40)
ll.insert(50)

print("Original Linked List:")
ll.display()

ll.reverse()

print("\nReversed Linked List:")
ll.display()
