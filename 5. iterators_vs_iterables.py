# scenario: Streaming large dataset
class DataStream:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        value = self.data[self.index]
        self.index += 1
        return value


# Iterable (can be iterated over)
large_dataset = [1, 2, 3, 4, 5]
print("Iterable:", large_dataset)

# Iterator (maintains state)
stream = DataStream(large_dataset)
print("Iterator values:")
for item in stream:  # Iterator is consumed
    print(f"{item}")

# Demonstration of iterator exhaustion
print("Next call after exhaustion:", list(stream))  # Empty list
