from collections import deque

class MovingAverage:
    def __init__(self, size):
        self.queue = deque()
        self.size = size
        self.total = 0

    def calaverage(self, val):
        # Push into queue
        self.queue.append(val)

        # Addition
        self.total += val

        # Check window size
        if len(self.queue) > self.size:

            # Remove oldest element
            lastele = self.queue.popleft()

            # Remove oldest element from total
            self.total -= lastele

        # Calculate average
        average = self.total / len(self.queue)

        return average


def main():
    size, n = map(int, input().split())
    values = list(map(int, input().split()))

    obj = MovingAverage(size)

    result = []

    for val in values:
        average = obj.calaverage(val)
        result.append(average)

    # Print formatted result
    print("[" + ",".join(f"{x:.5f}" for x in result) + "]")


if __name__ == "__main__":
    main()