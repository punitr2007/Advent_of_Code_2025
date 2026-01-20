class ArrayADT:
    def __init__(self, capacity=20):
        self.capacity = capacity  
        self.length = 0           
        self.data = []           

    def display(self):
        print("Array Elements:", self.data)

    def append(self, x):
        if self.length < self.capacity:
            self.data.append(x)
            self.length += 1
        else:
            print("Error: Array is full")

    def insert(self, index, x):
        if index < 0 or index > self.length:
            print("Error: Index out of bounds")
            return
        if self.length >= self.capacity:
            print("Error: Array is full")
            return

        self.data.append(None) 
        for i in range(self.length, index, -1):
            self.data[i] = self.data[i-1]
        
        self.data[index] = x
        self.length += 1

    def delete(self, index):
        if index < 0 or index >= self.length:
            print("Error: Index out of bounds")
            return None
        
        removed_value = self.data[index]
        
        for i in range(index, self.length - 1):
            self.data[i] = self.data[i+1]
            
        self.data.pop() 
        self.length -= 1
        return removed_value

    def get(self, index):
        if 0 <= index < self.length:
            return self.data[index]
        return None

    def set_val(self, index, x):
        if 0 <= index < self.length:
            self.data[index] = x
        else:
            print("Error: Index out of bounds")

    def _linear_search_recursive(self, index, x):
        if index >= self.length:
            return -1
        if self.data[index] == x:
            return index
        return self._linear_search_recursive(index + 1, x)

    def search_linear(self, x):
        return self._linear_search_recursive(0, x)

    def _binary_search_recursive(self, low, high, x):
        if low > high:
            return -1
        
        mid = (low + high) // 2
        if self.data[mid] == x:
            return mid
        elif x < self.data[mid]:
            return self._binary_search_recursive(low, mid - 1, x)
        else:
            return self._binary_search_recursive(mid + 1, high, x)

    def search_binary(self, x):
        return self._binary_search_recursive(0, self.length - 1, x)

    def _max_recursive(self, n):
        if n == 0:
            return self.data[0]
        return max(self.data[n], self._max_recursive(n - 1))

    def get_max(self):
        if self.length == 0: return None
        return self._max_recursive(self.length - 1)

    def _min_recursive(self, n):
        if n == 0:
            return self.data[0]
        return min(self.data[n], self._min_recursive(n - 1))

    def get_min(self):
        if self.length == 0: return None
        return self._min_recursive(self.length - 1)

    def _reverse_recursive(self, start, end):
        if start >= end:
            return
        self.data[start], self.data[end] = self.data[end], self.data[start]
        self._reverse_recursive(start + 1, end - 1)

    def reverse(self):
        self._reverse_recursive(0, self.length - 1)

    def left_rotate(self):
        if self.length <= 1: return
        first = self.data[0]
        for i in range(self.length - 1):
            self.data[i] = self.data[i+1]
        self.data[self.length - 1] = first

    def left_shift(self):
        if self.length <= 1: return
        for i in range(self.length - 1):
            self.data[i] = self.data[i+1]
        self.data[self.length - 1] = 0 

arr = ArrayADT(capacity=10)

print("--- 1. Appending Elements ---")
arr.append(10)
arr.append(20)
arr.append(30)
arr.append(40)
arr.append(50)
arr.display()

print("\n--- 2. Inserting 15 at index 1 ---")
arr.insert(1, 15)
arr.display()

print("\n--- 3. Deleting element at index 2 (Value 20) ---")
removed = arr.delete(2)
print(f"Removed: {removed}")
arr.display()

print("\n--- 4. Recursive Linear Search for 40 ---")
idx = arr.search_linear(40)
print(f"Found 40 at index: {idx}")

print("\n--- 5. Recursive Binary Search for 30 ---")
idx_bin = arr.search_binary(30)
print(f"Found 30 via Binary Search at index: {idx_bin}")

print("\n--- 6. Recursive Max and Min ---")
print(f"Max Value: {arr.get_max()}")
print(f"Min Value: {arr.get_min()}")

print("\n--- 7. Set and Get ---")
arr.set_val(0, 99)
print(f"Set index 0 to 99. Get(0) = {arr.get(0)}")
arr.display()

print("\n--- 8. Recursive Reverse ---")
arr.reverse()
arr.display()

print("\n--- 9. Left Rotate ---")
arr.left_rotate() 
arr.display()