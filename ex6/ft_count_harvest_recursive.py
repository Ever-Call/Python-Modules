def ft_count_harvest_recursive(i=1, days=None):
    days = int(input("Days until harvest: ")) if days is None else days
    if i == days + 1:
        print("Harvest time!")
        return
    print(f"Day {i}")
    i += 1
    ft_count_harvest_recursive(i, days)

ft_count_harvest_recursive()
