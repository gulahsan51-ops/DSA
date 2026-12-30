def linearSearch(arr, targetVal):    # arr = the list, targetVal = what to find
  for i in range(len(arr)):          # i goes 0, 1, 2 ... last index
    if arr[i] == targetVal:          # is the current item the target?
      return i                       # yes: return its index and stop
  return -1                          # loop finished, so it isn't there

mylist = [3, 7, 2, 9, 5, 1, 8, 4, 6] # the list to search
x = 4                                # the value we want

result = linearSearch(mylist, x)     # call the function, save the answer

if result != -1:                     # anything except -1 means found
  print("Found at index", result)
else:
  print("Not found")