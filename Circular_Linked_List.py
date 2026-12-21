
# Circular Linked List Implementation in Python

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    # Insert a node at the end
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        temp = self.head

        while temp.next != self.head:
            temp = temp.next

        temp.next = new_node
        new_node.next = self.head

    # Display the linked list
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while True:
            print(temp.data, end=" -> ")
            temp = temp.next

            if temp == self.head:
                break

        print("(Back to Head)")

    # Search for an element
    def search(self, key):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while True:
            if temp.data == key:
                print(key, "found in the list")
                return

            temp = temp.next

            if temp == self.head:
                break

        print(key, "not found")

    # Delete a node
    def delete(self, key):
        if self.head is None:
            print("List is empty")
            return

        current = self.head
        previous = None

        while True:
            if current.data == key:

                # Only one node
                if current.next == self.head:
                    self.head = None

                # Delete head node
                elif current == self.head:
                    last = self.head

                    while last.next != self.head:
                        last = last.next

                    self.head = current.next
                    last.next = self.head

                # Delete another node
                else:
                    previous.next = current.next

                print(key, "deleted successfully")
                return

            previous = current
            current = current.next

            if current == self.head:
                break

        print(key, "not found")


# Main Program
cll = CircularLinkedList()

cll.insert(10)
cll.insert(20)
cll.insert(30)
cll.insert(40)

print("Circular Linked List:")
cll.display()

print("\nSearching:")
cll.search(30)

print("\nDeleting:")
cll.delete(20)

print("\nUpdated Linked List:")
cll.display()
