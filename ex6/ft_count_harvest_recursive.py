def ft_count_harvest_recursive(n: int | None = None) -> None:
    if n is None:
        ft_count_harvest_recursive(int(input("Days until harvest: ")))
        print("Harvest time!")
    else:
        if n < 1:
            return
        ft_count_harvest_recursive(n - 1)
        print("Day", n)
