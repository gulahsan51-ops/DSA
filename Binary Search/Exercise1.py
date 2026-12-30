def binarySearch(arr, targetVal):    # arr = sorted list, targetVal = what to find
  left = 0                           # first index of the search area
  right = len(arr) - 1               # last index of the search area

  while left <= right:               # keep going while items remain
    mid = (left + right) // 2        # middle index (// drops the decimal)

    if arr[mid] == targetVal:        # middle item is the target?
      return mid                     # found: return its index

    if arr[mid] < targetVal:         # target is bigger than the middle
      left = mid + 1                 # search the right half
    else:                            # target is smaller
      right = mid - 1                # search the left half

  return -1                          # nothing left, so not found

mylist = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]   # must be sorted
x = 11                               # value we want

result = binarySearch(mylist, x)     # call the function

if result != -1:                     # -1 means not found
  print("Found at index", result)
else:
  print("Not found")