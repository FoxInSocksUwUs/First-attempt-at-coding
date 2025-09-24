# this is a fucking mess holy 09/24/2025

from colorama import Fore, Back, Style
import random

# To do: History, Adventure narration, difficulty settings, color settings, 
# tips settings, difficulty scaling, items and item drops, damage types, weakness and
# resistances, enchantments, map (regions and dungeons with higher specific mobs spawn 
# rates), fights, inventory, searches, classes, 02/05/2024

# LITERALLY EVERYTHING PRETTY MUCH?? (i haven't touched this since) 09/24/2025

# Player class
class Player:
    def __init__(self, charname: str, health: int, atk: int, deF: int, exp: int, lvl: int, dodge: int):
        self.charname = charname
        self.health = f'{health:.0f}'
        self.atk = f'{atk:.0f}'
        self.deF = f'{deF:.0f}'
        self.exp = exp
        self.lvl = lvl
        self.dodge = f'{dodge:.0f}'

# Enemy class
class Enemy:
    def __init__(self, enemy: str, health: int, atk: int, deF: int, weakness: str, exp: int, dodge: int, spwnchance: int):
        self.enemy = enemy
        self.health = health
        self.atk = f'{atk:.0f}'
        self.deF = f'{deF:.0f}'
        self.weakness = weakness
        self.exp = exp
        self.dodge = f'{dodge:.0f}'
        self.spwnchance = spwnchance

while True:
    # Basic Game menu
    print("Fox's (Simple) Game\n")
    print('Play')
    print('Settings')
    print('Exit\n')
    menu_choice = input('')
    print('')
    match menu_choice:
        case 'Play':
            break
        case 'Settings':
            print('Difficulty')
            print('Color')
            print('Tips')
            print('Return\n')
            options_choice = input('')
            print('')
            match options_choice:
                case "Difficulty":
                    print('Hard')
                    print('Normal')
                    print('Easy')
                    print('Return\n')
                    difficulty_choice = input('')
                    print('')
                    match difficulty_choice:
                        case "Hard":
                            print('Hard mode\n') # To do 02/05/2024
                        case "Normal":
                            print('Normal mode\n') # To do 02/05/2024
                        case "Easy:":
                            print('Easy mode\n') # To do 02/05/2024
                        case "Return\n":
                            continue
                        case _:
                            continue
                case "Color":
                    print('HP Color: ')
                    print('ATK Color: ')
                    print('ATKSPD Color: ') # To do 02/05/2024
                    print('DEF Color: \n')
                case 'Tips':
                    print('Tips[ON/OFF]\n') # To do 02/05/2024
                case "Return\n":
                    continue
                case _:
                    continue
        case 'Exit':
            exit()
        case _:
            continue

# Starting level
lvl = 1

# Stats
player = Player(input('Name your character: '), 1000+lvl*160, int(10+lvl*4.5)*(1+lvl*0.02), 5+lvl*1.25, int (80+((lvl*lvl)/9801)*300600), 1, (5/100)*100+lvl*0.2)
slime = Enemy('Slime', 50+lvl*6, (10+lvl*3)*(0.5+lvl*0.004), 4+lvl*0.8, 'None', int (6+((lvl*lvl)/900)*314), (3/100)*100+lvl*0.2,int (50+(-(lvl*lvl)/7668)*566))
skeleton = Enemy('Skeleton', 80+lvl*12, (18+lvl*6)*(1+lvl*0.0048), 3+lvl*0.8, 'Bludgeoning', int (8+((lvl*lvl)/900)*512), (4/100)*100+lvl*0.2,int (35+(-(lvl*4661)/10000)))
zombie = Enemy('Zombie', 100+lvl*20.8, (50+lvl*7.5)*(0.25+lvl*0.004), 8+lvl*1, 'Slashing', int (10+((lvl*lvl)/900)*717), (2/100)*100+lvl*0.1,int (23+((lvl*4663)/10300)))
vampire = Enemy('Vampire', 130+lvl*15.2, (25+lvl*6.3)*(2+lvl*0.0064), 7+lvl*0.8, 'Piercing', int (18+((lvl*lvl)/900)*1015), (6/100)*100+lvl*0.3,int (8+((lvl*4667)/10000)))
werewolf = Enemy('Werewolf', 160+lvl*22.64, (30+lvl*8.49)*(1.2+lvl*0.0048), 10+lvl*(1), 'None', int (24+((lvl*lvl)/900)*1163), (4/100)*100+lvl*0.2,int (5+((lvl*4664)/10191)))
print('')
# wtf are these numbers qwhat 09/24/2025

playerBattleHealth = float(player.health)

monstFight = []
monstFightLen = len(monstFight)

def slimeAttack():
    global playerBattleHealth
    damage = float(slime.atk) - float(player.deF)
    dodgeNumber = random.randint(1,100)
    if(dodgeNumber >= float(player.dodge)):
        playerBattleHealth = float(playerBattleHealth) - float(damage)
        print(f"{player.charname} took {damage:.0f} damage! it's health was reduced to: {playerBattleHealth:.0f}\n")
    if(dodgeNumber <= float(player.dodge)):
        print(f'{player.charname} dodged the attack and took no damage!\n')
def skeletonAttack():
    global playerBattleHealth
    damage = float(skeleton.atk) - float(player.deF)
    dodgeNumber = random.randint(1,100)
    if(dodgeNumber >= float(player.dodge)):
        playerBattleHealth = float(playerBattleHealth) - float(damage)
        print(f"{player.charname} took {damage:.0f} damage! it's health was reduced to: {playerBattleHealth:.0f}\n")
    if(dodgeNumber <= float(player.dodge)):
        print(f'{player.charname} dodged the attack and took no damage!\n')
def zombieAttack():
    global playerBattleHealth
    damage = float(zombie.atk) - float(player.deF)
    dodgeNumber = random.randint(1,100)
    if(dodgeNumber >= float(player.dodge)):
        playerBattleHealth = float(playerBattleHealth) - float(damage)
        print(f"{player.charname} took {damage:.0f} damage! it's health was reduced to: {playerBattleHealth:.0f}\n")
    if(dodgeNumber <= float(player.dodge)):
        print(f'{player.charname} dodged the attack and took no damage!\n')
def vampireAttack():
    global playerBattleHealth
    damage = float(vampire.atk) - float(player.deF)
    dodgeNumber = random.randint(1,100)
    if(dodgeNumber >= float(player.dodge)):
        playerBattleHealth = float(playerBattleHealth) - float(damage)
        print(f"{player.charname} took {damage:.0f} damage! it's health was reduced to: {playerBattleHealth:.0f}\n")
    if(dodgeNumber <= float(player.dodge)):
        print(f'{player.charname} dodged the attack and took no damage!\n')
def werewolfAttack():
    global playerBattleHealth
    damage = float(werewolf.atk) - float(player.deF)
    dodgeNumber = random.randint(1,100)
    if(dodgeNumber >= float(player.dodge)):
        playerBattleHealth = float(playerBattleHealth) - float(damage)
        print(f"{player.charname} took {damage:.0f} damage! it's health was reduced to: {playerBattleHealth:.0f}\n")
    if(dodgeNumber <= float(player.dodge)):
        print(f'{player.charname} dodged the attack and took no damage!\n')


#i'm sure there's an easier way to do this past fox... 09/24/2025


def attackSlime():
    slimeBattleHealth = float(slime.health)
    while slimeBattleHealth > 0:
        dodgeNumber = random.randint(1,100)
        damage = float(player.atk) - float(slime.deF)
        if(dodgeNumber >= float(slime.dodge)):
            slimeBattleHealth = float(slimeBattleHealth) - float(damage)
            print(f"{slime.enemy} took {damage:.0f} damage! It's health was reduced to: {slimeBattleHealth:.0f}\n")
        if(dodgeNumber <= float(slime.dodge)):
            print(f'{slime.enemy} dodged the attack and took no damage!\n')
        if(slimeBattleHealth < 0):
            monstFight.remove('Slime')
        if(slimeBattleHealth > 0):
            slimeAttack()
def attackSkeleton():
    skeletonBattleHealth = float(skeleton.health)
    while skeletonBattleHealth > 0:
        dodgeNumber = random.randint(1,100)
        damage = float(player.atk) - float(skeleton.deF)
        if(dodgeNumber >= float(skeleton.dodge)):
            skeletonBattleHealth = float(skeletonBattleHealth) - float(damage)
            print(f"{skeleton.enemy} took {damage:.0f} damage! It's health was reduced to: {skeletonBattleHealth:.0f}\n")
        if(dodgeNumber <= float(skeleton.dodge)):
            print(f'{skeleton.enemy} dodged the attack and took no damage!\n')
        if(skeletonBattleHealth < 0):
            monstFight.remove('Skeleton')
        if(skeletonBattleHealth > 0):
            skeletonAttack()
def attackZombie():
    zombieBattleHealth = float(zombie.health)
    while zombieBattleHealth > 0:
        dodgeNumber = random.randint(1,100)
        damage = float(player.atk) - float(zombie.deF)
        if(dodgeNumber >= float(zombie.dodge)):
            zombieBattleHealth = float(zombieBattleHealth) - float(damage)
            print(f"{zombie.enemy} took {damage:.0f} damage! It's health was reduced to: {zombieBattleHealth:.0f}\n")
        if(dodgeNumber <= float(zombie.dodge)):
            print(f'{zombie.enemy} dodged the attack and took no damage!\n')
        if(zombieBattleHealth < 0):
            monstFight.remove('Zombie')
        if(zombieBattleHealth > 0):
            zombieAttack()
def attackVampire():
    vampireBattleHealth = float(vampire.health)
    while vampireBattleHealth > 0:
        dodgeNumber = random.randint(1,100)
        damage = float(player.atk) - float(vampire.deF)
        if(dodgeNumber >= float(vampire.dodge)):
            vampireBattleHealth = float(vampireBattleHealth) - float(damage)
            print(f"{vampire.enemy} took {damage:.0f} damage! It's health was reduced to: {vampireBattleHealth:.0f}\n")
        if(dodgeNumber <= float(vampire.dodge)):
            print(f'{vampire.enemy} dodged the attack and took no damage!\n')
        if(vampireBattleHealth < 0):
            monstFight.remove('Vampire')
        if(vampireBattleHealth > 0):
            vampireAttack()
def attackWerewolf():
    werewolfBattleHealth = float(werewolf.health)
    while werewolfBattleHealth > 0:
        dodgeNumber = random.randint(1,100)
        damage = float(player.atk) - float(werewolf.deF)
        if(dodgeNumber >= float(werewolf.dodge)):
            werewolfBattleHealth = float(werewolfBattleHealth) - float(damage)
            print(f"{werewolf.enemy} took {damage:.0f} damage! It's health was reduced to: {werewolfBattleHealth:.0f}\n")
        if(dodgeNumber <= float(werewolf.dodge)):
            print(f'{werewolf.enemy} dodged the attack and took no damage!\n')
        if(werewolfBattleHealth < 0):
            monstFight.remove('Werewolf')
        if(werewolfBattleHealth > 0):
            werewolfAttack()


#okay i gfive up reading through all of this 09/24/2025


def encounter():
    global monstFight
    global monstFightLen
    # Number of mobs in a random encounter
    ren = random.randint(1,5)
    match ren:
        case 1:
            print(f'{ren} monster appear!')
        case _:
            print(f'{ren} monsters appear!')
    print('')

    # Chance of enchantment
    enchants = []
    enchanted = []
    match ren:
        case 1:
            reen = random.randint(0,1)
            match reen:
                case 0:
                    enchants.append('None')
                case _:
                    for i in range(reen):
                        reen = random.randint(1,100)
                        if reen > (70/100)*100:
                            enchanted.append('Enchanted')
        case 2:
            reen = random.randint(0,2)
            match reen:
                case 0:
                    enchants.append('None')
                case _:
                    for i in range(reen):
                        reen = random.randint(1,100)
                        if reen > (70/100)*100:
                            enchanted.append('Enchanted')
        case 3:
            reen = random.randint(0,3)
            match reen:
                case 0:
                    enchants.append('None')
                case _:
                    for i in range(reen):
                        reen = random.randint(1,100)
                        if reen > (70/100)*100:
                            enchanted.append('Enchanted')
        case 4:
            reen = random.randint(0,4)
            match reen:
                case 0:
                    enchants.append('None')
                case _:
                    for i in range(reen):
                        reen = random.randint(1,100)
                        if reen > (70/100)*100:
                            enchanted.append('Enchanted')
        case 5:
            reen = random.randint(0,5)
            match reen:
                case 0:
                    enchants.append('None')
                case _:
                    for i in range(reen):
                        reen = random.randint(1,100)
                        if reen > (70/100)*100:
                            enchanted.append('Enchanted')

    enchanted_len = len(enchanted)
    print(f'{enchanted_len} of them are enchanted monsters!')
    print('')

    # Random encounter enchants
    match enchanted_len:
        case 0:
            pass
        case _:
            for i in range(enchanted_len):
                ree = random.randint(1,5)
                match ree:
                    case 1:
                        enchants.append('Strength')
                    case 2:
                        resis = random.randint(1,3)
                        match resis:
                            case 1:
                                enchants.append('Slashing resistance')
                            case 2:
                                enchants.append('Bludgeoning resistance')
                            case 3:
                                enchants.append('Piercing resistance')
                    case 3:
                        enchants.append('Speed')
                    case 4:
                        enchants.append('vampirism')
                    case 5:
                        enchants.append('Weakness')

    # Monsters on encounter
    monsters_list = []

    i = 1
    while i <= ren:
        rem = random.randint(1,5)
        match rem:
            case 1:
                spawn = random.randint(1,100)
                if (spawn <= int(slime.spwnchance)):
                    monsters_list.append('Slime')
                else:
                    i = i - 1
            case 2:
                spawn = random.randint(1,100)
                if (spawn <= int(skeleton.spwnchance)):        
                    monsters_list.append('Skeleton')
                else:
                    i = i - 1
            case 3:
                spawn = random.randint(1,100)
                if (spawn <= int(zombie.spwnchance)):
                    monsters_list.append('Zombie')
                else:
                    i = i - 1
            case 4:
                spawn = random.randint(1,100)
                if (spawn <= int(vampire.spwnchance)):
                    monsters_list.append('Vampire')
                else:
                    i = i - 1
            case 5:
                spawn = random.randint(1,100)
                if (spawn <= int(werewolf.spwnchance)):
                    monsters_list.append('Werewolf')
                else:
                    i = i - 1
        i = i + 1

    monsters_list_len = len(monsters_list)
    enchants_len = len(enchants)

    # Battle info for player
    monsters_list.reverse()
    print(monsters_list)
    monsters_list.reverse()
    enchants.reverse()
    print(enchants)
    enchants.reverse()
    print('')

    # Monster info for player
    i = 0
    while i < monsters_list_len:
        i += 1
        monster0 = monsters_list.pop()
        match monster0:
            case 'Slime':
                print(f'{Fore.WHITE}{slime.enemy}.') 
                print(f'{Fore.GREEN}HP: {slime.health}         {Fore.YELLOW}ATK: {slime.atk}')
                print(f'{Fore.BLUE}DEF: {slime.deF}')
                print(f'{Fore.LIGHTBLACK_EX}Special weakness: {slime.weakness}')
                if(enchants.count('None') == 1):
                    print(f'{Fore.WHITE}Enchantment: None{Style.RESET_ALL}')
                elif(enchants_len < 1):
                    print(f'{Fore.WHITE}Enchantment: None{Style.RESET_ALL}')
                else:
                    m_enchant = enchants.pop()
                    enchants_len = len(enchants)
                    print(f'{Fore.RED}Enchantment: {m_enchant}{Style.RESET_ALL}')
                monstFight.append('Slime')
                monstFightLen = monstFightLen + 1
                print('')
            case 'Skeleton':
                print(f'{Fore.WHITE}{skeleton.enemy}.') 
                print(f'{Fore.GREEN}HP: {skeleton.health}         {Fore.YELLOW}ATK: {skeleton.atk}')
                print(f'{Fore.BLUE}DEF: {skeleton.deF}')
                print(f'{Fore.LIGHTBLACK_EX}Special weakness: {skeleton.weakness}')
                if(enchants.count('None') == 1):
                    print(f'{Fore.WHITE}Enchantment: None{Style.RESET_ALL}')
                elif(enchants_len < 1):
                    print(f'{Fore.WHITE}Enchantment: None{Style.RESET_ALL}')
                else:
                    m_enchant = enchants.pop()
                    enchants_len = len(enchants)
                    print(f'{Fore.RED}Enchantment: {m_enchant}{Style.RESET_ALL}')
                monstFight.append('Skeleton')
                monstFightLen = monstFightLen + 1
                print('')
            case 'Zombie':
                print(f'{Fore.WHITE}{zombie.enemy}.')             
                print(f'{Fore.GREEN}HP: {zombie.health}         {Fore.YELLOW}ATK: {zombie.atk}')
                print(f'{Fore.BLUE}DEF: {zombie.deF}')
                print(f'{Fore.LIGHTBLACK_EX}Special weakness: {zombie.weakness}')
                if(enchants.count('None') == 1):
                    print(f'{Fore.WHITE}Enchantment: None{Style.RESET_ALL}')
                elif(enchants_len < 1):
                    print(f'{Fore.WHITE}Enchantment: None{Style.RESET_ALL}')
                else:
                    m_enchant = enchants.pop()
                    enchants_len = len(enchants)
                    print(f'{Fore.RED}Enchantment: {m_enchant}{Style.RESET_ALL}')
                monstFight.append('Zombie')
                monstFightLen = monstFightLen + 1
                print('')
            case 'Vampire':
                print(f'{Fore.WHITE}{vampire.enemy}.') 
                print(f'{Fore.GREEN}HP: {vampire.health}         {Fore.YELLOW}ATK: {vampire.atk}')
                print(f'{Fore.BLUE}DEF: {vampire.deF}')
                print(f'{Fore.LIGHTBLACK_EX}Special weakness: {vampire.weakness}')
                if(enchants.count('None') == 1):
                    print(f'{Fore.WHITE}Enchantment: None{Style.RESET_ALL}')
                elif(enchants_len < 1):
                    print(f'{Fore.WHITE}Enchantment: None{Style.RESET_ALL}')
                else:
                    m_enchant = enchants.pop()
                    enchants_len = len(enchants)
                    print(f'{Fore.RED}Enchantment: {m_enchant}{Style.RESET_ALL}')
                monstFight.append('Vampire')
                monstFightLen = monstFightLen + 1
                print('')
            case 'Werewolf':
                print(f'{Fore.WHITE}{werewolf.enemy}.') 
                print(f'{Fore.GREEN}HP: {werewolf.health}         {Fore.YELLOW}ATK: {werewolf.atk}')
                print(f'{Fore.BLUE}DEF: {werewolf.deF}')
                print(f'{Fore.LIGHTBLACK_EX}Special weakness: {werewolf.weakness}')
                if(enchants.count('None') == 1):
                    print(f'{Fore.WHITE}Enchantment: None{Style.RESET_ALL}')
                elif(enchants_len < 1):
                    print(f'{Fore.WHITE}Enchantment: None{Style.RESET_ALL}')
                else:
                    m_enchant = enchants.pop()
                    enchants_len = len(enchants)
                    print(f'{Fore.RED}Enchantment: {m_enchant}{Style.RESET_ALL}')
                monstFight.append('Werewolf')
                monstFightLen = monstFightLen + 1
                print('')
    print(monstFight)
    print(monstFightLen)
    print('')
    while monstFightLen > 0:
        match monstFightLen:
            case 1:
                monstRandAtk = random.randint(1,1)
                match monstRandAtk:
                    case 1:
                        atkRandMonst = monstFight[0]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                monstPlayerAtk = monstFight[0]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
            case 2:
                monstRandAtk = random.randint(1,2)
                match monstRandAtk:
                    case 1:
                        atkRandMonst = monstFight[0]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                    case 2:
                        atkRandMonst = monstFight[1]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                monstPlayerAtk = monstFight[0]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
                monstPlayerAtk = monstFight[1]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
            case 3:
                monstRandAtk = random.randint(1,3)
                match monstRandAtk:
                    case 1:
                        atkRandMonst = monstFight[0]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                    case 2:
                        atkRandMonst = monstFight[1]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                    case 3:
                        atkRandMonst = monstFight[2]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                monstPlayerAtk = monstFight[0]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
                monstPlayerAtk = monstFight[1]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
                monstPlayerAtk = monstFight[2]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
            case 4:
                monstRandAtk = random.randint(1,4)
                match monstRandAtk:
                    case 1:
                        atkRandMonst = monstFight[0]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                    case 2:
                        atkRandMonst = monstFight[1]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                    case 3:
                        atkRandMonst = monstFight[2]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                    case 4:
                        atkRandMonst = monstFight[3]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                monstPlayerAtk = monstFight[0]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
                monstPlayerAtk = monstFight[1]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
                monstPlayerAtk = monstFight[2]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
                monstPlayerAtk = monstFight[3]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
            case 5:
                monstRandAtk = random.randint(1,5)
                match monstRandAtk:
                    case 1:
                        atkRandMonst = monstFight[0]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                    case 2:
                        atkRandMonst = monstFight[1]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                    case 3:
                        atkRandMonst = monstFight[2]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                    case 4:
                        atkRandMonst = monstFight[3]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                    case 5:
                        atkRandMonst = monstFight[4]
                        print(f'{player.charname} is targeting {atkRandMonst}!\n')
                        match atkRandMonst:
                            case 'Slime':
                                attackSlime()
                            case 'Skeleton':
                                attackSkeleton()
                            case 'Zombie':
                                attackZombie()
                            case 'Vampire':
                                attackVampire()
                            case 'Werewolf':
                                attackWerewolf()
                        monstFightLen = monstFightLen - 1
                        print(monstFight)
                        print(monstFightLen)
                        print('')
                        continue
                monstPlayerAtk = monstFight[0]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
                monstPlayerAtk = monstFight[1]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
                monstPlayerAtk = monstFight[2]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
                monstPlayerAtk = monstFight[3]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()
                monstPlayerAtk = monstFight[4]
                match monstPlayerAtk:
                    case 'Slime':
                        slimeAttack()
                    case 'Skeleton':
                        skeletonAttack()
                    case 'Zombie':
                        zombieAttack()
                    case 'Vampire':
                        vampireAttack()
                    case 'Werewolf':
                        werewolfAttack()

# Fixed spawn chance
if(int(slime.spwnchance) <= 15):
    int(slime.spwnchance) == 15
if (int(skeleton.spwnchance) < 15):
    int(skeleton.spwnchance) == 15
if(int(zombie.spwnchance) > 28):
    int(zombie.spwnchance) == int(zombie.spwnchance) + 17
if(lvl > 9):
    int(vampire.spwnchance) == int(vampire.spwnchance) + 13
if(lvl > 12):
    int(vampire.spwnchance) == int(vampire.spwnchance) + 5
if(lvl > 9):
    int(werewolf.spwnchance) == int(werewolf.spwnchance) + 11
if(lvl > 14):
    int(werewolf.spwnchance) == int(werewolf.spwnchance) + 10

# Player actions and info
print(f'{Fore.BLACK}_____________________________________________________')
print('')
print(f' {Fore.WHITE}{player.charname}:')
print(f'{Fore.GREEN} HP: {player.health}  {Fore.YELLOW}ATK: {player.atk}  {Fore.BLUE}DEF: {player.deF}          LVL: {player.lvl}')
print(f'{Fore.BLACK} ___________________________________________________ ')
print(f'{Fore.BLACK}|           |            |               |          |')
print(f'{Fore.BLACK}|   {Fore.RED}FIGHT{Fore.BLACK}   |   {Fore.GREEN}SEARCH{Fore.BLACK}   |   {Fore.BLUE}INVENTORY{Fore.BLACK}   |   {Fore.WHITE}MENU{Fore.BLACK}   |')
print(f'{Fore.BLACK}|___________|____________|_______________|__________|{Style.RESET_ALL}')
print(f'')

# IMEAN I'M ACTUALLY PROUD OF THIS ONE OKAY 09/24/2025

game_choice = input('')
print('')

match game_choice:
    case 'Fight':
        encounter()

print('End')