bases = {'Assassin':{'hp': 5, 'attack': 13, 'defence': 5, 'mattack': 0, 'mdefence': 3, 'evasion': 5, 'stealth': 18, 'perception': 8}, 
'Barbarian':{'hp': 9, 'attack': 14, 'defence': 6, 'mattack': 0, 'mdefence': 3, 'evasion': 5, 'stealth': 13, 'perception': 5}, 
'Elementalist':{'hp': 4, 'attack': 11, 'defence': 5, 'mattack': 15, 'mdefence': 5, 'evasion': 3, 'stealth': 13, 'perception': 5}, 
'Knight':{'hp': 7, 'attack': 13, 'defence': 7, 'mattack': 0, 'mdefence': 3, 'evasion': 4, 'stealth': 13, 'perception': 5}, 
'Mystic':{'hp': 5, 'attack': 12, 'defence': 6, 'mattack': 14, 'mdefence': 4, 'evasion': 3, 'stealth': 14, 'perception': 6}, 
'Sorcerer':{'hp': 4, 'attack': 11, 'defence': 5, 'mattack': 15, 'mdefence': 5, 'evasion': 3, 'stealth': 13, 'perception': 5}, 
'Warlock':{'hp': 5, 'attack': 12, 'defence': 5, 'mattack': 12, 'mdefence': 4, 'evasion': 3, 'stealth': 13, 'perception': 5}}
profs = list(bases.keys())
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
encs = [6,8,10,12,14]
indices = [0,0,0,0,0,0,1,1,1,2,2,2,2,3,3,3,4,4,4]
mins = {'Sorcerer':{'INT':9,'PSY':9},
    'Mystic':{'PSY':9},
    'Elementalist':{'INT':9,'PSY':9},
    'Warlock':{'INT':11,'PSY':9},
    'Assassin':{'REF':12,'INT':9,'PSY':9}}

def valid_stats(job,base_line,data):
    # player stats match profession min reqs?
    valid = True
    if job in mins:
        res = [data[k] >= v for k,v in mins[job].items()]
        if not(all(res)):
            valid = False
    return valid

def update_base(job,base_line,data):
    for k,v in data.items(): 
        if k in effects:
            idx = indices[v]
            fx = dict(zip(mod_chars[k],effects[k][idx]))
            for fk,fv in fx.items():
                base_line[fk] += fv

def show_table(v,n):
    for row in v:
        print(row)
    for row in n:
        print(row)
        
# ======== MAIN PROGRAM =========
def main():
    running = True
    while running:
        print('Enter FIVE dice rolls, separated by commas')
        rolls = list(map(int,input('Rolls: ').split(',')))
        player = dict(zip(chars,rolls))
        cans = []
        cants = []
        print('** CHARACTERISTICS **')
        for k,v in player.items():
            print(f'{k} : {v:2}')
        enc_max = encs[indices[player['STR']]]
        print(f'\nEncumberance limit : {enc_max} items')
        print('\n\t\t',end='')
        print('\t'.join(s[:2].upper() for s in stats))
        for prof in profs:
            tmp = ''
            if valid_stats(prof,bases[prof],player):
                update_base(prof,bases[prof],player)
                tmp += f'{prof:16}'
                tmp += '\t'.join(f'{x:2}' for x in bases[prof].values())
                cans.append(tmp)
            else:
                cants.append(f'{prof:16} \t\t-- REQUIREMENTS NOT MET --')
        show_table(cans,cants)
        rerun = input('Run again? ')
        if rerun[0].upper() != 'Y':
            running = False

if __name__ == '__main__':
    main()
    
