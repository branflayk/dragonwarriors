import csv

with open('base_values.csv',mode='r',newline='') as base_file:
    bases_d = csv.DictReader(base_file)
    bases = list(bases_d)

profs = [b['profession'] for b in bases]
chars = ['STR','REF','INT','PSY','LOO']
stats = ['hp','attack','defence','mattack','mdefence',
         'evasion','stealth','perception']
mod_chars = {'STR':['attack','defence'],
             'REF':['attack','defence','evasion','stealth'],
             'INT':['attack','defence','mattack','mdefence'],
             'PSY':['mdefence','perception','mattack']}
effects = {'STR':[[-2,-1],[-1,0],[0,0],[1,0],[2,1]],
           'REF':[[-1,-2,-2,-1],[0,-1,-1,0],[0,0,0,0],[0,1,1,0],[1,2,2,1]],
           'INT':[[-1,-1,-1,-1],[0,0,0,0],[0,0,0,0],[0,0,0,0],[1,1,1,1]],
           'PSY':[[-2,-1,0],[-1,0,0],[0,0,0],[1,0,1],[2,1,2]]}
indices = [0,0,0,0,0,0,1,1,1,2,2,2,2,3,3,3,4,4,4]
mins = {'Sorcerer':{'INT':9,'PSY':9},
    'Mystic':{'PSY':9},
    'Elementalist':{'INT':9,'PSY':9},
    'Warlock':{'INT':11,'PSY':9},
    'Assassin':{'REF':12,'INT':9,'PSY':9}}

for row in bases:
    for s in stats:
        row[s] = int(row[s])

def update_base(base_line,data):
    #print('p=',profession,'d=',data)
    print('updating ',base_line) #['profession'])
    for k,v in player.items():
        if k in effects:
            idx = indices[v]
            fx = dict(zip(mod_chars[k],effects[k][idx]))
            print(fx)
            for fk,fv in fx.items():
                player['profession'][base_line['profession']][fk]+=fv
                print(player)

# ======== MAIN PROGRAM =========
rolls = [17,18,11,10,7] # for testing, LATER=input list 
prof = 0 #index of assassin, LATER=work through each entry in profs list
player = dict(zip(chars,rolls))
print('=== BASE VALUES ===')
for k,v in bases[prof].items():
    print(f'{k:14} = {v:2}')
update_base(bases[prof],player)
# need to pass the roll & what char it is for?
