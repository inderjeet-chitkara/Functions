#Write a function to generate fibonacci series
def fibo(n):
    if n==0 or n==1:
        return 1
    else:
        return fibo(n-1)+fibo(n-2)
for i in range(10):
    print(fibo(i))

#Function to count even and odd numbers in a list
def count_even_odd(lst):
    even_count = 0
    odd_count = 0
    for num in lst:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return even_count, odd_count
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even, odd = count_even_odd(numbers)
print(f"Even numbers: {even}, Odd numbers: {odd}")

#Function to remove duplicates from a list
def remove_duplicates(lst):
    return list(set(lst))
original_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = remove_duplicates(original_list)
print(f"Original list: {original_list}")
print(f"List after removing duplicates: {unique_list}")

#Function to sort list (ascending/descending)
def sort_list(lst, ascending=True):
    return sorted(lst, reverse=not ascending)
numbers = [5, 2, 9, 1, 5, 6]
sorted_asc = sort_list(numbers, ascending=True)
sorted_desc = sort_list(numbers, ascending=False)
print(f"Original list: {numbers}")
print(f"Sorted ascending: {sorted_asc}")
print(f"Sorted descending: {sorted_desc}")

#Function to find second largest element
def second_largest(lst):
    unique_lst = list(set(lst))
    unique_lst.sort()
    if len(unique_lst) < 2:
        return None
    return unique_lst[-2]
numbers = [3, 1, 4, 4, 5, 5, 2]
second_largest_number = second_largest(numbers)
print(f"Second largest number in the list: {second_largest_number}")

#Function to merge two lists
def merge_lists(lst1, lst2):
    return lst1 + lst2
list1 = [1, 2, 3]
list2 = [4, 5, 6]
merged_list = merge_lists(list1, list2)
print(f"Merged list: {merged_list}")

#Function to search an element in list
def search_element(lst, element):
    return element in lst
numbers = [1, 2, 3, 4, 5]
element_to_search = 3
found = search_element(numbers, element_to_search)
print(f"Element {element_to_search} found in list: {found}")

#Function to convert list to tuple
def list_to_tuple(lst):
    return tuple(lst)
numbers = [1, 2, 3, 4, 5]
numbers_tuple = list_to_tuple(numbers)
print(f"List: {numbers}")
print(f"Tuple: {numbers_tuple}")

#Function to find length of tuple
def tuple_length(tpl):
    return len(tpl)
numbers_tuple = (1, 2, 3, 4, 5)
length = tuple_length(numbers_tuple)
print(f"Length of tuple {numbers_tuple}: {length}")

#Function to find union and intersection of sets
def union_intersection(set1, set2):
    union_set = set1.union(set2)
    intersection_set = set1.intersection(set2)
    return union_set, intersection_set
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
union_set, intersection_set = union_intersection(set_a, set_b)
print(f"Union: {union_set}")
print(f"Intersection: {intersection_set}")

#Function to count key-value pairs in dictionary
def count_key_value_pairs(dct):
    return len(dct)
sample_dict = {'a': 1, 'b': 2, 'c': 3}
count = count_key_value_pairs(sample_dict)
print(f"Number of key-value pairs in dictionary: {count}")

#Function to find maximum value in dictionary
def max_value_in_dict(dct):
    return max(dct.values())
sample_dict = {'a': 10, 'b': 20, 'c': 15}
max_value = max_value_in_dict(sample_dict)
print(f"Maximum value in dictionary: {max_value}")

#Function to sort dictionary by keys
def sort_dict_by_keys(dct):
    return dict(sorted(dct.items()))
sample_dict = {'b': 2, 'a': 1, 'c': 3}
sorted_dict = sort_dict_by_keys(sample_dict)
print(f"Dictionary sorted by keys: {sorted_dict}")

#Function to sort dictionary by values
def sort_dict_by_values(dct):
    return dict(sorted(dct.items(), key=lambda item: item[1]))
sample_dict = {'a': 3, 'b': 1, 'c': 2}
sorted_dict = sort_dict_by_values(sample_dict)
print(f"Dictionary sorted by values: {sorted_dict}")

#Function to check key existence in dictionary
def check_key_existence(dct, key):
    return key in dct
sample_dict = {'a': 1, 'b': 2, 'c': 3}
key_to_check = 'b'
exists = check_key_existence(sample_dict, key_to_check)
print(f"Key '{key_to_check}' exists in dictionary: {exists}")

#Function to merge two dictionaries
def merge_dictionaries(dct1, dct2):
    merged_dict = dct1.copy()
    merged_dict.update(dct2)
    return merged_dict
dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}
merged_dict = merge_dictionaries(dict1, dict2)
print(f"Merged dictionary: {merged_dict}")

#Function to remove a key from dictionary
def remove_key_from_dict(dct, key):
    if key in dct:
        del dct[key]
    return dct
sample_dict = {'a': 1, 'b': 2, 'c': 3}
key_to_remove = 'b'
updated_dict = remove_key_from_dict(sample_dict, key_to_remove)
print(f"Dictionary after removing key '{key_to_remove}': {updated_dict}")