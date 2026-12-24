class twostack:

    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def push(self, element):
        self.stack1.append(element)

    def pop(self):

        # Check whether stack2 is empty
        if not self.stack2:

            # Transfer all elements
            while self.stack1:
                element = self.stack1.pop()
                self.stack2.append(element)

        # Remove and return the top element
        return self.stack2.pop()

    def peek(self):

        # Check whether stack2 is empty
        if not self.stack2:

            # Transfer all elements
            while self.stack1:
                element = self.stack1.pop()
                self.stack2.append(element)

        # Return without removing
        return self.stack2[-1]

    def empty(self):
        return not self.stack1 and not self.stack2


def main():
    q = int(input())

    # Create queue object
    queue = twostack()

    for _ in range(q):
        line = input().split()

        # Get operation name
        operation = line[0]

        if operation == "push":
            element = int(line[1])
            queue.push(element)

        elif operation == "pop":
            print(queue.pop())

        elif operation == "peek":
            print(queue.peek())

        elif operation == "empty":
            print(str(queue.empty()).lower())


if __name__ == "__main__":
    main()