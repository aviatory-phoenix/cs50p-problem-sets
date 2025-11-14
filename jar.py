# Definition of class Jar to model a jar of cookies
class Jar:

    # Capacity set to 12
    def __init__(self, capacity=12):
        self.capacity = capacity
        self.size = 0

    # print(object) to output n cookie emojis (where n = number of cookies in the jar)
    def __str__(self):
        return "🍪" * self.size

    # Instance method to deposit n cookies to the jar
    def deposit(self, n):
        # n must be a non-negative integer
        try:
            n = int(n)
        except ValueError:
            raise ValueError("Please enter an integer!")

        if n < 0:
            raise ValueError("Please enter a positive number!")

        # Number of deposited cookies must not exceed the jar's capacity
        if self.size + n <= self.capacity:
            self.size += n
        else:
            raise ValueError(f"The maximum capacity of the jar is {self.capacity}!")

    # Instance method to withdraw n cookies from the jar
    def withdraw(self, n):
        # n must be a non-negative integer
        try:
            n = int(n)
        except ValueError:
            raise ValueError("Please enter an integer!")

        if n < 0:
            raise ValueError("Please enter a positive number!")

        # Number of withdrawn cookies must not exceed the jar's capacity
        if self.size - n >= 0:
            self.size -= n
        else:
            raise ValueError(f"There are only {self.size} cookies left in the jar!")

    # Getter
    @property
    def capacity(self):
        return self._capacity

    # Setter ensures capacity is a non-negative integer
    @capacity.setter
    def capacity(self, capacity):
        try:
            capacity = int(capacity)
        except ValueError:
            raise ValueError("Capacity must be an integer")
        if capacity < 0:
            raise ValueError("Capacity cannot be negative")
        self._capacity = capacity

    # Getter
    @property
    def size(self):
        return self._size

    # Setter 
    @size.setter
    def size(self, size):
        self._size = size
