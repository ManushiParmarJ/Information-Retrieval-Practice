# def intersect(posting1,posting2):
#     result=[]
#     i=0
#     j=0
#     while i<len(posting1) and j<len(posting2):
#         if posting1[i]==posting2[j]:
#             result.append(posting1[i])
#             i=i+1
#             j=j+1
#         elif posting1[i]<posting2[j]:
#             i=i+1
#         else:
#             j=j+1

#     return result

# posting1 = [1,3,5,8,12]
# posting2 = [2,3,7,8,15]

# print(intersect(posting1, posting2))

"""
merge_algorithm.py

Implements Boolean retrieval operations on sorted posting lists
using the merge (two-pointer) algorithm.
"""


def intersect(posting1, posting2):
    """
    AND Operation
    Returns documents present in both posting lists.

    Example:
    posting1 = ['doc1', 'doc3', 'doc5']
    posting2 = ['doc1', 'doc4', 'doc5']

    Output:
    ['doc1', 'doc5']
    """

    i = 0
    j = 0

    result = []

    while i < len(posting1) and j < len(posting2):

        if posting1[i] == posting2[j]:

            result.append(posting1[i])
            i += 1
            j += 1

        elif posting1[i] < posting2[j]:

            i += 1

        else:

            j += 1

    return result


def union(posting1, posting2):
    """
    OR Operation
    Returns all unique documents from both posting lists.

    Example:
    posting1 = ['doc1', 'doc3']
    posting2 = ['doc2', 'doc3']

    Output:
    ['doc1', 'doc2', 'doc3']
    """

    i = 0
    j = 0

    result = []

    while i < len(posting1) and j < len(posting2):

        if posting1[i] == posting2[j]:

            result.append(posting1[i])
            i += 1
            j += 1

        elif posting1[i] < posting2[j]:

            result.append(posting1[i])
            i += 1

        else:

            result.append(posting2[j])
            j += 1

    while i < len(posting1):

        result.append(posting1[i])
        i += 1

    while j < len(posting2):

        result.append(posting2[j])
        j += 1

    return result


def difference(posting1, posting2):
    """
    NOT Operation
    Returns documents present in posting1 but not in posting2.

    Example:
    posting1 = ['doc1', 'doc3', 'doc5']
    posting2 = ['doc3']

    Output:
    ['doc1', 'doc5']
    """

    i = 0
    j = 0

    result = []

    while i < len(posting1) and j < len(posting2):

        if posting1[i] == posting2[j]:

            i += 1
            j += 1

        elif posting1[i] < posting2[j]:

            result.append(posting1[i])
            i += 1

        else:

            j += 1

    while i < len(posting1):

        result.append(posting1[i])
        i += 1

    return result


if __name__ == "__main__":

    posting1 = ['doc1', 'doc3', 'doc5']
    posting2 = ['doc2', 'doc3', 'doc5']

    print("=" * 50)
    print("Posting List 1:", posting1)
    print("Posting List 2:", posting2)

    print("\nAND (Intersection)")
    print(intersect(posting1, posting2))

    print("\nOR (Union)")
    print(union(posting1, posting2))

    print("\nNOT (Difference)")
    print(difference(posting1, posting2))