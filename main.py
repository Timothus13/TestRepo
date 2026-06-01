def all_but_last(items):
    if not items:
        return None
    return items[:-1]


if __name__ == "__main__":
    print(all_but_last([1, 2, 3, 4, 5]))
    print(all_but_last(["a", "d", 1, 3, 4, None]))
    print(all_but_last([]))
