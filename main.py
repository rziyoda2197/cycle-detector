class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        if not self.head:
            self.head = Node(data)
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = Node(data)

    def has_cycle(self):
        tortoise = self.head
        hare = self.head

        while tortoise and hare and hare.next:
            tortoise = tortoise.next
            hare = hare.next.next

            if tortoise == hare:
                return True

        return False

# Test
linked_list = LinkedList()
linked_list.append(1)
linked_list.append(2)
linked_list.append(3)
linked_list.append(4)

# Cikl qo'shish
linked_list.head.next.next.next.next = linked_list.head.next

print(linked_list.has_cycle())  # True

# Cikl yo'q
linked_list.head.next.next.next.next = None

print(linked_list.has_cycle())  # False
