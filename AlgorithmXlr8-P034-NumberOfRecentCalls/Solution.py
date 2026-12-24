from collections import deque
class Recentcounter:

    def __init__(self):
        self.queue = deque()


    def ping(self, t):
        # add timestamps 
        self.queue.append(t)
         # Calculate lower boundary
        lower_bound = t-3000

         # Remove all expired requests
        while self.queue and self.queue[0] < lower_bound:
            self.queue.popleft()
        
         # Return number of valid requests
        return len(self.queue)

def main():
    n = int(input())
    pings = list(map(int, input().split()))

    counter = Recentcounter()
    result = []

    for i in pings:
        result.append(counter.ping(i))

    # Print output without spaces
    print(str(result).replace(" ", ""))

if __name__ == "__main__":
    main()
