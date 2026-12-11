# show different options for character based on dice rolls
import csv
import random

ATK,DFN,MAT,MDF,EVA,STL,PER = range(7)
professions = ['Assassin', 'Barbarian', 'Elementalist',
               'Knight', 'Mystic', 'Sorcerer', 'Warlock']
stats = ['STR','REF','INT','PSY','LOO']
effects = {'STR':[[-2,-1],[-1,0],[0,0],[1,0],[2,1]],
           'REF':[[-1,-2,-2,-1],[0,-1,-1,0],[0,0,0,0],[0,1,1,0],[1,2,2,1]],
           'INT':[[-1,-1,-1,-1],[0,0,0,0],[0,0,0,0],[1,1,1,1]],
           'PSY':[[-2,-1,0],[-1,0,0],[0,0,0],[1,0,1],[2,1,2]]}
ranges = [[3,4,5],[6,7,8],[9,10,11,12],[13,14,15],[16,17,18]]
bases = {}

with open('base_values.csv',newline='') as base_file:
    reader = csv.reader(base_file)
    for idx,row in enumerate(reader):
        if idx>0:
            print(row)
            key = row[0]
            bases[key] = {}
            bases[key]['hp'] = int(row[1])
            bases[key]['stats'] = list(map(int,row[2::]))

##rolls = list(
##    map(int,
##        input("Enter numbers: ")
##        .split()
##        )
##    )
            
# for testing
rolls = [17,18,11,10,7]
prof = 0 # idx of assassin profession
print('=== BASE VALUES ===')
print(bases[professions[prof]])
print(f"HP  = 1d6 + {bases[professions[prof]]['hp']}")
for idx,roll in enumerate(rolls):
    print(f'{stats[idx]} = {roll}')
    rng_idx = [(i,v.index(roll)) for i,v in enumerate(ranges) if roll in v][0][0]
    indices = []
    match stats[idx]:
        case 'STR':
            indices = [ATK,DFN]
        case 'REF':
            indices = [ATK,DFN,EVA,STL]
        case 'INT':
            indices = [ATK,DFN,MAT,MDF]
        case 'PSY':
            indices = [MDF,PER,MAT]
    for x,i in enumerate(indices):
        bases[professions[prof]]['stats'][i] += effects[stats[idx]][rng_idx][x]
        print("i=",i,bases[professions[prof]]['stats'])
