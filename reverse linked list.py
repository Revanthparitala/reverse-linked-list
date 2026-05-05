class node:
    def __init__(self, data):
        self.data = data
        self.next = None
def insert_end(head, data):
    newnode = node(data)
    if head is None:
        return newnode
    temp = head
    while temp.next:
        temp = temp.next
    temp.next = newnode
    return head
def reverse(head):
    prev = None
    current = head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev
def display(head):
    if head is None:
        print("List is empty")
        return
    temp = head
    while temp:
        print(temp.data, end='->')
        temp = temp.next
    print("Tail")
head=None
n=int(input("Enter the number of nodes: "))
for i in range(n):
    data=int(input("Enter the data: "))
    head=insert_end(head, data)
print("Original List:")
display(head)
head=reverse(head)
print("Reversed List:")
display(head)