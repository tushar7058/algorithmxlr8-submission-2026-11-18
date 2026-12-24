class minstack:

    def __init__(self):
        self.stack = []
        self.min_stack = [] # to maintain min stack
        
    def push (self , val):
        # Always push into original stack
        self.stack.append(val)

         # Check if minimum stack is empty
        if not self.min_stack:
            self.min_stack.append(val)

        else:
            # Compare incoming value with previous minimum
            if val < self.min_stack[-1]:
                self.min_stack.append(val)
            else:
                self.min_stack.append(self.min_stack[-1])
    
    
    def pop(self):
        # Check whether original stack is not empty
        if self.stack:
            self.stack.pop()
        # Remove top element from original stack
            self.min_stack.pop()
        # Remove top element from minimum stack
    
    def top(self):
    # Return the last element of original stack
        return self.stack[-1]
    
    def getMin(self):
        return self.min_stack[-1]
            

def main():
    q = int(input())

    # Create an object of minstack
    obj = minstack()

    for _ in range(q):
        line = input().split()

        # Extract operation
        operation = line[0]

        if operation == "push":
            val = int(line[1])
            obj.push(val)

        elif operation == "pop":
            obj.pop()

        elif operation == "top":
            print(obj.top())

        elif operation == "getMin":
            print(obj.getMin())


if __name__ == "__main__":
    main()

