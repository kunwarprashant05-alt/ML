class Search:
    def linear_search(self, arr, target):
        for i in range(len(arr)):
            if arr[i] == target:
                return i
        return -1

    def binary_search(self, arr, target):
        arr.sort()  # Ensure the array is sorted
        left, right = 0, len(arr) - 1
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
def main():
    search_instance = Search()
    arr = list(map(int, input("Enter a list of numbers separated by spaces: ").split()))
    target = int(input("Enter the target number to search for: "))

    print("\nChoose the search method:")
    print("1. Linear Search")
    print("2. Binary Search")
    choice = input("Enter your choice (1 or 2): ")

    if choice == '1':
        result = search_instance.linear_search(arr, target)
        if result != -1:
            print(f"Element found at index {result} using Linear Search.")
        else:
            print("Element not found using Linear Search.")
    elif choice == '2':
        result = search_instance.binary_search(arr, target)
        if result != -1:
            print(f"Element found at index {result} using Binary Search.")
    else:
        print("Invalid choice. Please select 1 or 2.")

if __name__ == "__main__":
    main()  
