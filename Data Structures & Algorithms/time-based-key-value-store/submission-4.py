class TimeMap:

    def __init__(self):
        self.keyStore = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        value_pair = (value, timestamp)
        if key not in self.keyStore:
            self.keyStore[key] = []
        self.keyStore[key].append(value_pair)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.keyStore:
            return ""
        
        return self.binary_search_pairs(self.keyStore[key], timestamp)[0]

    def binary_search_pairs(self, values, time):
        left, right = 0, len(values) - 1
        res_index = -1  # will store the index of the pair with the largest t <= time
        while left <= right:
            mid = left + (right - left) // 2
            if values[mid][1] <= time:
                # This is a valid candidate
                res_index = mid
                left = mid + 1  # see if there's an even later timestamp <= time
            else:
                # values[mid][1] > time, go left
                right = mid - 1
        
        if res_index == -1:
            # means all stored timestamps were > time
            return ("", 0)  # or just return "" if you're only storing the value

        # return the pair at res_index
        return values[res_index]
