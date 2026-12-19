"""ft_package module for counting elements in a list."""


def count_in_list(lst: list, item: str) -> int:
    """
    Count occurrences of an item in a list.
    
    Args:
        lst: The list to search in
        item: The item to count
        
    Returns:
        The number of times item appears in lst
    """
    return lst.count(item)
