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
indices = [0,0,0,0,0,0,1,1,1,2,2,2,2,3,3,3,4,4,4]
mins = {'Sorcerer':{'INT':9,'PSY':9},
    'Mystic':{'PSY':9},
    'Elementalist':{'INT':9,'PSY':9},
    'Warlock':{'INT':11,'PSY':9},
    'Assassin':{'REF':12,'INT':9,'PSY':9}}

def update_base(job,base_line,data):
    # player stats match profession min reqs?
    if job in mins:
        res=[data[k]>=v for k,v in mins[prof].items()]
        print(res)
    for k,v in data.items(): 
        if k in effects:
            idx = indices[v]
            fx = dict(zip(mod_chars[k],effects[k][idx]))
            for fk,fv in fx.items():
                base_line[fk]+=fv

# ======== MAIN PROGRAM =========
rolls = [17,6,11,10,7] # for testing, LATER=input list 
player = dict(zip(chars,rolls))
for k,v in player.items():
    print(f'{k:2} : {v}')
print('\n\t\t',end='')
print('\t'.join(s[:2].upper() for s in stats))
for prof in profs:
    update_base(prof,bases[prof],player)
    print(f'{prof:16}',end='')
    print('\t'.join(f'{x:2}' for x in bases[prof].values()))
