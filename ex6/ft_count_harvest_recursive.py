def ft_count_harvest_recursive() -> None:
    days: int = int(input("Days until harvest: "))

    def helper_function(i: int) -> None:
        if i > days:
            print("Harvest time!")
        else:
            print(f"Day {i}")
            helper_function(i + 1)
    helper_function(1)
