#DCC character generator
#by Alexandre Seite
#V0
#06/16/22
import random

Ability_dictionary = { 3 :[' -3 ',-3,'No spellasting possible','No spellcasting possible'],
		       4 :[' -2 ',-2,'-2 spells (min 1)','1'],
	               5 :[' -2 ',-2,'-2 spells (min 1)','1'],
		       6 :[' -1 ',-1,'-1 spells (min 1)','1'],
		       7 :[' -1 ',-1,'-1 spells (min 1)','1'],
		       8 :[' -1 ',-1,'No adjustment','2'],
		       9 :['None',0,'No adjustment','2'],
		       10:['None',0,'No adjustment','3'],
		       11:['None',0,'No adjustment','3'],
		       12:['None',0,'No adjustment','4'],
		       13:[' +1 ',1,'No adjustment','4'],
		       14:[' +1 ',1,'+1 spells','4'],
		       15:[' +1 ',1,'+1 spells','5'],
		       16:[' +2 ',2,'+1 spells','5'],
		       17:[' +2 ',2,'+2 spells','5'],
		       18:[' +3 ',3,'+2 spells','5']}

Luck_score = ['Harsh winter: All attack rolls',
	      'The bull: Melee Attack rolls',
	      'Fortunate date: Missile fire attack rolls',
              'Raised by wolves: Unarmed attack rolls',
	      'Conceived on horseback: Mounted attack rolls',
              'Born on the battlefield: Damage rolls',
	      'Path of the bear: Melee damage rolls',
              'Hawkeye: Missile fire damage rolls',
	      'Pack hunter: Attack and damage rolls for 0-level starting weapon',
              'Born under the loom: Skill checks (including thief skills)',
	      "Fox's cunning: Find/disable traps",
	      'Four-leafed clover: Find secret doors',
	      'Seventh son: Spell checks',
              'The raging storm: Spell damage',
              'Righteous heart: turn unholy checks',
              'Survived the plague: Magical healing',
              'Lucky sign: Saving throws',
              'Guardian angel: Savingh throws to escape traps',
	      'Survived a spider bite: Saving throws against poison',
              'Struck by lightning: Reflex saving throws',
              'Lived through famine: Fortitude saving throw',
              'Resisted temptation: Willpower saving throw',
              'Charmed house: Armor Class',
              'Speed of the cobra: Initiative',
              'Bountiful harvest: Hit points (each levels)',
              "Warrior's arm: Critical hit table (double mod!)",
              'Unholy house: Corruption rolls',
              'The Broken Star: Fumbles (double mod!)',
              'Birdsong: Number of languages',
              'Wild child: Speed (each +1/-1 = +5/-5)']

Equipment_list = ['Backpack','Candle','Chain, 10 feet','Chalk, 1 piece','Chest, empty','Crowbar','Flask,empty','Flint & steel',
		  'Grappling hook','Hammer, small','Holy symbol','Holy water, 1 vial','Iron spike','Lantern','Mirror, Hand-sized',
                  'Oil, 1 flask','Pole, 10-foot','Rations, 1 day','Rope, 50 feet','Sack, large','Sack, small',"thieve's tools",
                  'Torch','Waterskin']

Farmer_list = ['Potato ','Wheat ','Turnip ','Corn ','Rice ','Parsnip ','Radish ','Rutabaga ']

Occupation_dictionary = {1  :['Alchemist','Staff','Oil, 1 flask'],
                         2  :['Animal Trainer','Club','Pony'],
                         3  :['Armorer','Hammer (club)','Iron Helmet'],
                         4  :['Astrologer','Dagger','Spyglass'],
                         5  :['Barber','Razor (dagger)','Scissors'],
                         6  :['Beadle','Staff','Holy symbol'],
                         7  :['Beekeeper','Staff','Jar of honey'],
                         8  :['Blacksmith','Hammer (club)','Steel tongs'],
                         9  :['Butcher','Cleaver (axe)','Side of beef'],
                         10 :['Caravan guard','Short sword','Linen, 1 yard'],
                         11 :['Cheesemaker','Cudgel (staff)','Stinky cheese'],
                         12 :['Cobbler','Awl (dagger)','Shoehorn'],
                         13 :['Confidence artist','Dagger','Quality cloak'],
                         14 :['Cooper','Crowbar (club)','Barrel'],
                         15 :['Costermonger','Knife (dagger)','Fruit'],
                         16 :['Cutpurse','Dagger','Small chest'],
                         17 :['Ditch digger','Shovel (staff)','Fine dirt, 1lb'],
                         18 :['Dock worker','Pole (staff)','1 late RPG book'],
                         19 :['Dwarven apothecarist','Cudgel (staff)','Steel vial'],
                         20 :['Dwarven blacksmith','Hammer (club)','Mithril, 1 oz'],
                         21 :['Dwarven chest-maker','Chisel (dagger)','Wood, 10lbs'],
                         22 :['Dwarven herder','Staff','Sow'],
                         23 :['Dwarven miner','Pick (club)','Lantern'],
                         24 :['Dwarven miner','Pick (club)','Lantern'],
                         25 :['Dwarven mushroom-farmer','Shovel (staff)','Sack'],
                         26 :['Dwarven rat-catcher','Club','Net'],
                         27 :['Dwarven stonemason','Hammer (club)','Fine stone, 10lbs'],
                         28 :['Dwarven stonemason','Hammer (club)','Fine stone, 10lbs'],
                         29 :['Elven artisan','Staff','Clay, 1lb'],
                         30 :['Elven barrister','Quill (darts)','Book'],
                         31 :['Elven chandler','Scissors (dagger)','Candles, 20'],
                         32 :['Elven falconer','Dagger','Falcon'],
                         33 :['Elven forester','Staff','Herbs, 1lb'],
                         34 :['Elven forester','Staff','Herbs, 1lb'],
                         35 :['Elven glassblower','Hammer (club)','Glass beads'],
                         36 :['Elven navigator','Shortbow','Spyglass'],
                         37 :['Elven sage','Dagger','Parchement and quill pen'],
                         38 :['Elven sage','Dagger','Parchement and quill pen'],
                         39 :['Farmer','Pitchfork (spear)','Hen'],
                         40 :['Farmer','Pitchfork (spear)','Hen'],
                         41 :['Farmer','Pitchfork (spear)','Hen'],
                         42 :['Farmer','Pitchfork (spear)','Hen'],
                         43 :['Farmer','Pitchfork (spear)','Hen'],
                         44 :['Farmer','Pitchfork (spear)','Hen'],
                         45 :['Farmer','Pitchfork (spear)','Hen'],
                         46 :['Farmer','Pitchfork (spear)','Hen'],
                         47 :['Farmer','Pitchfork (spear)','Hen'],
                         48 :['Fortune-teller','Dagger','Tarot deck'],
                         49 :['Gambler','Club','Dice'],
                         50 :['Gong farmer','Trowel (dagger)','Sack of night soil'],
                         51 :['Grave digger','Shovel (staff)','Trowel'],
                         52 :['Grave digger','Shovel (staff)','Trowel'],
                         53 :['Guild beggar','Sling','Crutches'],
                         54 :['Guild beggar','Sling','Crutches'],
                         55 :['Halfling chicken butcher','Hand axe','Chicken meat, 5 lbs'],
                         56 :['Halfling dyer','Staff','Fabric, 3 yards'],
                         57 :['Halfling dyer','Staff','Fabric, 3 yards'],
                         58 :['Halfling glovemaker','Awl (dagger)','Gloves, 4 pairs'],
                         59 :['Halfling gypsy','Sling','Hex doll'],
                         60 :['Halfling haberdasher','Scissors (dagger)','Fine suits, 3 sets'],
                         61 :['Halfling mariner','Knife (dagger)','Sailcloth, 2 yards'],
                         62 :['Halfling moneylender','Short sword','5gp, 10sp, 200cp'],
                         63 :['Halfling trader','Short sword','20sp'],
                         64 :['Halfling vagrant','Club','Begging bowl'],
                         65 :['Healer','Club','Holy water, 1 vial'],
                         66 :['Herbalist','Club','Herbs, 1lb'],
                         67 :['Herder','Staff','Herding dog'],
                         68 :['Hunter','Shortbow','Deer pelt'],
                         69 :['Hunter','Shortbow','Deer pelt'],
                         70 :['Indentured servant','Staff','Locket'],
                         71 :['Jester','Darts','Silk clothes'],
                         72 :['Jeweler','Dagger','Gem worth 20gp'],
                         73 :['Locksmith','Dagger','Fine tools'],
                         74 :['Mendicant','Club','Cheese dip'],
                         75 :['Mercenary','Longsword','Hide armor'],
                         76 :['Merchant','Dagger','4gp, 14sp, 27cp'],
                         77 :['Miller/baker','Club','Flour, 1lb'],
                         78 :['Minstrel','Dagger','Ukelele'],
                         79 :['Noble','Longsword','Gold ring worth 10gp'],
                         80 :['Orphan','Club','Rag doll'],
                         81 :['Ostler','Staff','Bridle'],
                         82 :['Outlaw','Short sword','Leather armor'],
                         83 :['Rope maker','Knife (dagger)','Rope, 100 feet'],
                         84 :['Scribe','Quill (darts)','Parchement, 10 sheets'],
                         85 :['Shaman','Mace','Herbs, 1lb'],
                         86 :['Slave','Club','Strange-looking rock'],
                         87 :['Smuggler','Sling','Waterproof sack'],
                         88 :['Soldier','Spear','Shield'],
                         89 :['Squire','Longsword','Steel helmet'],
                         90 :['Squire','Longsword','Steel helmet'],
                         91 :['Tax collector','Longsword','100cp'],
                         92 :['Trapper','Sling','Badger pelt'],
                         93 :['Trapper','Sling','Badger pelt'],
                         94 :['Urchin','Stick (club)','Begging bowl'],
                         95 :['Wainwright','Club','Pushcart'],
                         96 :['Weaver','Dagger','Fine suit of clothes'],
                         97 :["Wizard's apprentice",'Dagger','Black grimoire'],
                         98 :['Woodcutter','Handaxe','Bundle of wood'],
                         99 :['Woodcutter','Handaxe','Bundle of wood'],
                         100:['Woodcutter','Handaxe','Bundle of wood']}

Blank_character = {'Strength':0,'Strength_disp':'','Strength_mod':0,
                   'Agility':0,'Agility_disp':'','Agility_mod':0,
                   'Stamina':0,'Stamina_disp':'','Stamina_mod':0,
                   'Personality':0,'Personality_disp':'','Personality_mod':0,
                   'Intelligence':0,'Intelligence_disp':'','Intelligence_mod':0,
                   'Luck':0,'Luck_disp':'','Luck_mod':0,
                   'Initiative':0,
		   'Max_Wiz_spell':'','Known_wiz_spell':'','Max_Cle_spell':'',
                   'Lucky_roll':'',
                   'Fort_save':0,
                   'Reflex_save':0,
                   'Will_save':0,
                   'random_equip':'',
                   'HP':0,
                   'starting_money':0,
                   'Occupation':'',
                   'Trained_weapon':'',
                   'Trade_good':'',
                   'melee_mod':0,
                   'range_mod':0}

def Create_char(cheat_char,max_char):
	Character_field = Blank_character.copy()
	if cheat_char:
		Character_field['Strength']=int(input("What's your Strength? (3-18)"))
	elif max_char:
		Character_field['Strength']= 18
	else:
		for i in range(3):
			Character_field['Strength'] += random.randint(1,6)

	Character_field['Strength_disp'] = Ability_dictionary[Character_field['Strength']][0]
	Character_field['Strength_mod'] = Ability_dictionary[Character_field['Strength']][1]
	Character_field['melee_mod'] = Ability_dictionary[Character_field['Strength']][1]

	if cheat_char:
		Character_field['Agility']=int(input("What's your Agility?(3-18)"))
	elif max_char:
		Character_field['Agility']= 18
	else:
		for i in range(3):
			Character_field['Agility'] += random.randint(1,6)
	Character_field['Agility_disp'] = Ability_dictionary[Character_field['Agility']][0]
	Character_field['Agility_mod'] = Ability_dictionary[Character_field['Agility']][1]
	Character_field['Initiative'] = Ability_dictionary[Character_field['Agility']][1]
	Character_field['Reflex_save'] = Ability_dictionary[Character_field['Agility']][1]
	Character_field['range_mod'] = Ability_dictionary[Character_field['Agility']][1]

	if cheat_char:
		Character_field['Stamina']=int(input("What's your Stamina? (3-18)"))
	elif max_char:
		Character_field['Stamina']= 18
	else:
		for i in range(3):
			Character_field['Stamina'] += random.randint(1,6)
	Character_field['Stamina_disp'] = Ability_dictionary[Character_field['Stamina']][0]
	Character_field['Stamina_mod'] = Ability_dictionary[Character_field['Stamina']][1]
	Character_field['Fort_save'] = Ability_dictionary[Character_field['Stamina']][1]

	if cheat_char:
		Character_field['Personality']=int(input("What's your Personality? (3-18)"))
	elif max_char:
		Character_field['Personality']= 18
	else:
		for i in range(3):
			Character_field['Personality'] += random.randint(1,6)
	Character_field['Personality_disp'] = Ability_dictionary[Character_field['Personality']][0]
	Character_field['Personality_mod'] = Ability_dictionary[Character_field['Personality']][1]
	Character_field['Will_save'] = Ability_dictionary[Character_field['Personality']][1]
	Character_field['Max_Cle_spell'] = Ability_dictionary[Character_field['Personality']][3]

	if cheat_char:
		Character_field['Intelligence']=int(input("What's your Intelligence? (3-18)"))
	elif max_char:
		Character_field['Intelligence']= 18
	else:
		for i in range(3):
			Character_field['Intelligence'] += random.randint(1,6)
	Character_field['Intelligence_disp'] = Ability_dictionary[Character_field['Intelligence']][0]
	Character_field['Intelligence_mod'] = Ability_dictionary[Character_field['Intelligence']][1]
	Character_field['Known_wiz_spell'] = Ability_dictionary[Character_field['Intelligence']][2]
	Character_field['Max_Wiz_spell'] = Ability_dictionary[Character_field['Intelligence']][3]

	if cheat_char:
		Character_field['Luck']=int(input("What's your Luck? (3-18)"))
	elif max_char:
		Character_field['Luck']= 18
	else:
		for i in range(3):
			Character_field['Luck'] += random.randint(1,6)
	Character_field['Luck_disp'] = Ability_dictionary[Character_field['Luck']][0]
	Character_field['Luck_mod'] = Ability_dictionary[Character_field['Luck']][1]

	if cheat_char:
		Character_field['HP'] = int(input("What's your HP?(1-4)"))+Character_field['Stamina_mod']
	elif max_char:
		Character_field['HP']= 7
	else:
		Character_field['HP'] = random.randint(1,4)+Character_field['Stamina_mod']
	if Character_field['HP'] < 1:
		Character_field['HP']=1

	if cheat_char or max_char:
		Luck_roll = int(input("What lucky roll do you want? (1-30)"))-1
	else:
		Luck_roll = random.randint(0,29)+Character_field['Luck_mod']
	if Luck_roll>29:
		Luck_roll-=30
	Character_field['Lucky_roll']=Luck_score[Luck_roll]
	if Luck_roll == 0 or Luck_roll == 1:
		Character_field['melee_mod'] += Character_field['Luck_mod']
	if Luck_roll == 0 or Luck_roll == 2:
		Character_field['range_mod'] += Character_field['Luck_mod']
	if Luck_roll == 16 or Luck_roll == 19:
		Character_field['Reflex_save'] += Character_field['Luck_mod']
	if Luck_roll == 16 or Luck_roll == 20:
		Character_field['Fort_save'] += Character_field['Luck_mod']
	if Luck_roll == 16 or Luck_roll == 21:
		Character_field['Will_save'] += Character_field['Luck_mod']
	if Luck_roll == 23:
		Character_field['Initiative'] += Character_field['Luck_mod']
	if Luck_roll == 24:
		Character_field['HP']+=Character_field['Luck_mod']
		if Character_field['HP'] < 1:
			Character_field['HP']=1

	if Character_field['melee_mod'] > -1:
		Character_field['melee_mod']= '+'+str(Character_field['melee_mod'])
	if Character_field['range_mod'] > -1:
		Character_field['range_mod']= '+'+str(Character_field['range_mod'])
	if Character_field['Reflex_save'] > -1:
		Character_field['Reflex_save']= '+'+str(Character_field['Reflex_save'])
	if Character_field['Fort_save'] > -1:
		Character_field['Fort_save']= '+'+str(Character_field['Fort_save'])
	if Character_field['Will_save'] > -1:
		Character_field['Will_save']= '+'+str(Character_field['Will_save'])

	if cheat_char:
		Character_field['starting_money'] = int(input("How about some money? How much do you want? (5-60)"))
	elif max_char:
		Character_field['starting_money']= 60
	else:
		for i in range(5):
			Character_field['starting_money'] += random.randint(1,12)

	if cheat_char or max_char:
		Character_field['random_equip'] = Equipment_list[int(input('What do you want to start with? (1-24)'))-1]
	else:
		Character_field['random_equip'] = Equipment_list[random.randint(0,23)]
	
	if cheat_char or max_char:
		Occupation = int(input('What occupation would you like? (1-100)'))
	else:
		Occupation = random.randint(1,100)
	Character_field['Occupation'] = Occupation_dictionary[Occupation][0]
	Character_field['Trained_weapon'] = Occupation_dictionary[Occupation][1]
	Character_field['Trade_good']= Occupation_dictionary[Occupation][2]
	if Occupation in range(39,48):
		if cheat_char or max_char:
			Character_field['Occupation']= Farmer_list[int(input('What kind of farmer are you? (1-8)'))-1] + Character_field['Occupation']
		else:
			Character_field['Occupation']= Farmer_list[random.randint(0,7)] + Character_field['Occupation']
	return(Character_field)

def Display_char(Character):
	print('Strength: ' + ' '*(2-len(str(Character['Strength'])))+ str(Character['Strength'])+' | '+ Character['Strength_disp']+' | Personality : ' +' '*(2-len(str(Character['Personality'])))+ str(Character['Personality'])+' | '+ Character['Personality_disp']+' | Fort  : ' + str(Character['Fort_save']))
	print('Agility : ' + ' '*(2-len(str(Character['Agility'])))+ str(Character['Agility'])+' | '+ Character['Agility_disp']+' | Intelligence: ' + ' '*(2-len(str(Character['Intelligence'])))+ str(Character['Intelligence'])+' | '+ Character['Intelligence_disp'] + ' | Reflex: ' + str(Character['Reflex_save']))
	print('Stamina : ' + ' '*(2-len(str(Character['Stamina'])))+ str(Character['Stamina'])+' | '+ Character['Stamina_disp']+' | Luck        : ' + ' '*(2-len(str(Character['Luck'])))+ str(Character['Luck'])+' | '+ Character['Luck_disp']+ ' | Will  : ' + str(Character['Will_save']))
	print('Health points: ' + str(Character['HP']) + ' | Initiative: ' + str(Character['Initiative']))
	print('Melee attack mod: ' + str(Character['melee_mod']) + ' | Ranged attack mod: ' + str(Character['range_mod']))
	print('Lucky roll | ' +Character['Lucky_roll'])
	print('Max cleric spell level: ' + Character['Max_Cle_spell'] + ' | Max wizard spell level: ' + Character['Max_Wiz_spell'])
	print('Wizard spells known: ' + Character['Known_wiz_spell'])
	print('Melee attack mod: ' + str(Character['melee_mod']) + ' | Ranged attack mod: ' + str(Character['range_mod']))
	print('Starting money: ' + str(Character['starting_money']) + 'cp | Random equipment: ' + Character['random_equip'])
	print('Occupation: ' + Character['Occupation'] + ' | Trained weapon: ' + Character['Trained_weapon'] + ' | Trade good: ' + Character['Trade_good'])
	print('------------------------------------------')

def Print_char(Character,filename):
	filename.write('Strength: ' + ' '*(2-len(str(Character['Strength'])))+ str(Character['Strength'])+' | '+ Character['Strength_disp']+' | Personality : ' +' '*(2-len(str(Character['Personality'])))+ str(Character['Personality'])+' | '+ Character['Personality_disp']+' | Fort  : ' + str(Character['Fort_save'])+'\n')
	filename.write('Agility : ' + ' '*(2-len(str(Character['Agility'])))+ str(Character['Agility'])+' | '+ Character['Agility_disp']+' | Intelligence: ' + ' '*(2-len(str(Character['Intelligence'])))+ str(Character['Intelligence'])+' | '+ Character['Intelligence_disp'] + ' | Reflex: ' + str(Character['Reflex_save'])+'\n')
	filename.write('Stamina : ' + ' '*(2-len(str(Character['Stamina'])))+ str(Character['Stamina'])+' | '+ Character['Stamina_disp']+' | Luck        : ' + ' '*(2-len(str(Character['Luck'])))+ str(Character['Luck'])+' | '+ Character['Luck_disp']+ ' | Will  : ' + str(Character['Will_save'])+'\n')
	filename.write('Health points: ' + str(Character['HP']) + ' | Initiative: ' + str(Character['Initiative'])+'\n')
	filename.write('Melee attack mod: ' + str(Character['melee_mod']) + ' | Ranged attack mod: ' + str(Character['range_mod'])+'\n')
	filename.write('Lucky roll | ' +Character['Lucky_roll']+'\n')
	filename.write('Max cleric spell level: ' + Character['Max_Cle_spell'] + ' | Max wizard spell level: ' + Character['Max_Wiz_spell']+'\n')
	filename.write('Wizard spells known: ' + Character['Known_wiz_spell']+'\n')
	filename.write('Melee attack mod: ' + str(Character['melee_mod']) + ' | Ranged attack mod: ' + str(Character['range_mod'])+'\n')
	filename.write('Starting money: ' + str(Character['starting_money']) + 'cp | Random equipment: ' + Character['random_equip']+'\n')
	filename.write('Occupation: ' + Character['Occupation'] + ' | Trained weapon: ' + Character['Trained_weapon'] + ' | Trade good: ' + Character['Trade_good']+'\n')
	filename.write('------------------------------------------\n')

def main():
	print('Player name?')
	Player_name = input()
	print('Generate how many characters?')
	Char_count = input()
	new_sheet = open('{}.txt'.format(Player_name),'w')
	if Char_count.isnumeric():
		Char_count = int(Char_count)
		for i in range(Char_count):
			new_char=Create_char(False,False)
			Display_char(new_char)
			Print_char(new_char,new_sheet)
	elif Char_count == "Let's cheat!":
		print("Sure, why don't we?")
		new_char=Create_char(True,False)
		print("Here's a totaly legit character!")
		Display_char(new_char)
		Print_char(new_char,new_sheet)
	elif Char_count == "Give me POWAH!":
		print("And POWAH you shall get!")
		new_char=Create_char(False,True)
		print("Here's a MAX POWAH character!")
		Display_char(new_char)
		Print_char(new_char,new_sheet)
	else:
		print("That's not a number!")

main()
