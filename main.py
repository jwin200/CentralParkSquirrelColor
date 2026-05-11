""" Translating 2018 Central Park Squirrel Census to a Weaving """
""" Jonah Winchell, Code Crafting Spring 2026 """

import csv
from random import random


GRID_SIZE = (42, 8)

def parse_csv(filename):
    grid_lookup = {
        'A': 0,
        'B': 1,
        'C': 2,
        'D': 3,
        'E': 4,
        'F': 5,
        'G': 6,
        'H': 7,
        'I': 8,
    }

    squirrels = []
    with open(filename, newline='') as datafile:
        reader = csv.reader(datafile)
        id = 1
        gray = 0
        black = 0
        red = 0

        for row in reader:
            # Skip any stray non-digit characters and squirrels without color
            if row[8] == '' or not row[3][0:2].isdigit():
                continue

            offsetX = random() / GRID_SIZE[0]
            offsetY = random() / GRID_SIZE[1]
            rawX = float(row[3][0:2])
            rawY = float(grid_lookup[f'{row[3][2].upper()}'])

            gridX = (rawX / GRID_SIZE[0]) + offsetX
            gridY = (rawY / GRID_SIZE[1]) + offsetY
            
            # Create squirrel object with all necessary data
            squirrel_object = {
                'UUID': id,
                'Color': row[8],
                'GridRaw': row[3],
                'GridX': gridX,
                'GridY': gridY
            }

            # Reduce total number of entries from ~3000 to ~150
            color = squirrel_object['Color']
            match color:
                case 'Gray':
                    gray += 1
                    if (gray % 25 == 0):
                        squirrels.append(squirrel_object)
                case 'Black':
                    black += 1
                    if (black % 10 == 0):
                        squirrels.append(squirrel_object)
                case 'Cinnamon':
                    red += 1
                    if (red % 10 == 0):
                        squirrels.append(squirrel_object)
            
            id += 1

    return squirrels

def main():
    squirrels = parse_csv('squirrel_census.csv')
    fieldnames = ['UUID', 'Color', 'GridRaw', 'GridX', 'GridY']

    with open('squirrels_final.csv', 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(squirrels)

    g = 0
    b = 0
    r = 0
    for s in squirrels:
        if s['Color'] == 'Gray':
            g += 1
        elif s['Color'] == 'Black':
            b += 1
        elif s['Color'] == 'Cinnamon':
            r += 1
    
    print(f'gray: {g}, black: {b}, red: {r}')


if __name__ == '__main__':
    main()