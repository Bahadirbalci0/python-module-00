def count_days(day: int, days: int):
    if day > days:
        return
    print("Day", day)
    count_days(day + 1, days)


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    count_days(1, days)
    print("Harvest time!")
