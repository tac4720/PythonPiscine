def count_in_list(names: list, target: str) -> int:
    """count target name in names and return"""
    count = 0
    for name in names:
        if name == target:
            count += 1
    return count
