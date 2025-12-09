class Stack:
    def __init__(self):
        self.stack = []

    # Push operation
    def push(self, item):
        self.stack.append(item)
        print(f"Pushed: {item}")

    # Pop operation
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty!")
            return None
        removed = self.stack.pop()
        print(f"Popped: {removed}")
        return removed

    # Display stack
    def display(self):
        print("Current Stack:", self.stack)


# Main Program
s = Stack()

# Push 5 elements
elements = [10, 20, 30, 40, 50]
for e in elements:
    s.push(e)

# Pop 2 elements
s.pop()
s.pop()

# Display remaining stack
s.display()