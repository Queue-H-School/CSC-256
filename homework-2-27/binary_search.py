def binary_search(olist, item):
    length = len(olist)
    middle = length // 2

    if(item == olist[middle]):
        return True

    if(length == 1 & item != olist[middle]):
        return False

    # item is less than olist[middle]
    if(item < olist[middle]):
        return binary_search(olist[0 : middle], item)

    if(item > olist[middle]):
        return binary_search(olist[middle + 1 : length + 1], item)


print(binary_search([2, 3, 4, 5], 5))
print(binary_search([2, 3, 4, 5], 7))
print(binary_search([2, 3, 4, 5], 3))