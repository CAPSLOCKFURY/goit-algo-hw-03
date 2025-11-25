import time

def print_rods(rods):
    for key in ['A', 'B', 'C']:
        print(f"Стрижень {key}: {rods[key]}")
    print()

def move_disk(source, target, rods):
    disk = rods[source].pop()

    rods[target].append(disk)

    print(f"Переміщення диска {disk}: {source} -> {target}")
    print_rods(rods)

def hanoi(n, source, auxiliary, target, rods):
    if n == 1:
        move_disk(source, target, rods)
        return

    # 1. Перемістити n-1 з Source на Auxiliary
    hanoi(n - 1, source, target, auxiliary, rods)

    # 2. Перемістити найбільший диск з Source на Target
    move_disk(source, target, rods)

    # 3. Перемістити n-1 з Auxiliary на Target
    hanoi(n - 1, auxiliary, source, target, rods)

def main():
    try:
        num_disks = int(input("Введіть кількість дисків: "))
        if num_disks < 1:
            print("Потрібен хоча б 1 диск.")
            return

        initial_tower = list(range(num_disks, 0, -1))

        rods = {
            'A': initial_tower,
            'B': [],
            'C': []
        }

        print("\nПочатковий стан:")
        print_rods(rods)

        hanoi(num_disks, 'A', 'B', 'C', rods)

        print("Готово!")

    except ValueError:
        print("Будь ласка, введіть число.")

if __name__ == "__main__":
    main()