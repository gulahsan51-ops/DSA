mylist = [64, 34, 25, 12, 22, 11, 90, 5]   # unsorted list

n = len(mylist)                  # number of items (8)
for i in range(n):               # i = the position we are filling
  min_index = i                  # assume the smallest is at i
  for j in range(i+1, n):        # check everything after i
     if mylist[j] < mylist[min_index]:     # found a smaller one?
       min_index = j             # remember its index
  mylist[i], mylist[min_index] = mylist[min_index], mylist[i]   # swap it into place

print(mylist)                    # print the sorted list