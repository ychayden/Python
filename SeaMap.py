def make_grid(size: int, tower: tuple, radius: int):
    map = []
    map_coor = []
    lit_coor = []
    for row in range(size):
        for col in range(size):
            map.append("•")
    tower_x, tower_y = int(tower[0]), int(tower[1])
    index = (tower_y)* size + tower_x
    map[index] = "T"
    for x in range(size):
        for y in range(size):
            map_coor.append((x, y))
    for cell in map_coor:
        dist = abs(tower_x - cell[0]) + abs(tower_y - cell[1])
        if dist <= radius and dist!=0 :
            lit_coor.append(cell)
    for coor in lit_coor:
        lit_index = coor[1] * size + coor[0]
        map[lit_index] = "#"
    return map

def render_grid(map: list):
    length = (len(map)) ** 0.5
    length = int(length)
    for i in range(0, len(map), length):
        print(*map[i:i + length])
        
def main():
    tower = ()
    while True:
        size = input("\nEnter Map Size:\n")
        try: 
            size = int(size)
        except ValueError:
            print("\nMap Size must be an integer.")
            continue
        if isinstance(size, int) and size<5:
            print("\n Map Size is at least 5.")
            continue
        else:
            break

    while True:
        tower = input("\nEnter Tower Position (x, y):\n").split(",")
        if len(tower) != 2:
            print("\nTower must be coordinates (x,y).")
            continue
        else: 
            tower_x, tower_y = tower
        try:
            tower_x = int(tower_x)
            tower_y = int(tower_y)
        except ValueError:
            print("\nCoordinates must be integers.")
            continue
    
        index_check = tower_y* size + tower_x
        if isinstance(tower, tuple) and index_check > size**2:
            print("\nCoordinates do not exist.")
            continue
        elif tower_x < 0 or tower_y < 0:
            print("\nCoordinates starts from (0,0).")
            continue
        else: 
            break

    while True:
        radius = input("\nEnter Light Radius:\n")
        try:
            radius = int(radius)
        except ValueError:
            print("\nRadius must be an integer.")
            continue
        if isinstance(radius, int) and radius < 1:
            print("\nRadius must be at least 1.")
            continue
        else: 
            break
    print()
    map = make_grid(size, tower, radius)
    render_grid(map)
    print()
    count = count_lit(map)
    print(f"No. of cell illuminated: {count}")

def count_lit(map: list):
    count = 0
    for cell in map:
        if cell == "#":
            count+=1
    return count

main()