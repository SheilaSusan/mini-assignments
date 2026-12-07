def findSecondSmallest(numbers):
    if len(numbers) < 2:
        #if list has only 2 numbers then exit the function and return None
        return None

    smallest = float('inf')
    second_smallest = float('inf')

    for num in numbers:
        #starts a loop that goes through each number
        if num < smallest:
            #
            second_smallest = smallest
            smallest = num
        elif smallest < num < second_smallest:
            second_smallest = num

    if second_smallest == float('inf'):
        return None
    return second_smallest

my_list =[12,45,2,41,30,8,6,4]
result = findSecondSmallest(my_list)
print(result)