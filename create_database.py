import os
from custom_functions import sql_commit
from custom_functions import convert_image_to_blob

#create witcher table
sql_create_witcher = '''
CREATE TABLE witcher (
    id INTEGER PRIMARY KEY,
    name TEXT,
    image BLOB,
    school TEXT,
    megascope_no INTEGER
);
'''

#create witcher blobs
eskel_blob = convert_image_to_blob("assets/witcher/eskel.png")
geralt_blob = convert_image_to_blob("assets/witcher/geralt.png")
lambert_blob = convert_image_to_blob("assets/witcher/lambert.png")
letho_blob = convert_image_to_blob("assets/witcher/letho.png")
vesemir_blob = convert_image_to_blob("assets/witcher/vesemir.png")

#insert witcher data
sql_insert_witcher = "INSERT INTO witcher VALUES (?,?,?,?,?)"
witcher_values = (
    (1, "Eskel", eskel_blob, "School of the Wolf", 101),
    (2, "Geralt of Rivia", geralt_blob, "School of the Wolf", 102),
    (3, "Lambert", lambert_blob, "School of the Wolf", 103),
    (4, "Letho of Gulet", letho_blob, "School of the Viper", 104),
    (5, "Vesemir", vesemir_blob, "School of the Wolf", 105)
)

#create monster table
sql_create_monster = '''
CREATE TABLE IF NOT EXISTS monster (
    id INTEGER PRIMARY KEY,
    name TEXT,
    image BLOB,
    type TEXT,
    difficulty_level INT,
    description TEXT
);
'''

#create monster blobs
chort_blob = convert_image_to_blob("assets/monster/chort.png")
drowner_blob = convert_image_to_blob("assets/monster/drowner.png")
ekimmara_blob = convert_image_to_blob("assets/monster/ekimmara.png")
fiend_blob = convert_image_to_blob("assets/monster/fiend.png")
foglet_blob = convert_image_to_blob("assets/monster/foglet.png")
ghoul_blob = convert_image_to_blob("assets/monster/ghoul.png")
harpy_blob = convert_image_to_blob("assets/monster/harpy.png")
leshen_blob = convert_image_to_blob("assets/monster/Leshen.png")
nekker_blob = convert_image_to_blob("assets/monster/nekker.png")
noonwraith_blob = convert_image_to_blob("assets/monster/noonwraith.png")
water_hag_blob = convert_image_to_blob("assets/monster/water_hag.png")
werewolf_blob = convert_image_to_blob("assets/monster/werewolf.png")
wyvern_blob = convert_image_to_blob("assets/monster/wyvern.png")

#insert monster data
sql_insert_monster = "INSERT INTO monster VALUES (?,?,?,?,?,?)"
monster_values = (
    (1, "Chort", chort_blob, "Ogroid", 3, "Chorts are the somewhat smaller kin of fiends and bumbakvetches. Yet any witcher who thinks their diminutive stature means they present no danger commits a grave error – the kind that can end his career permanently. These denizens of dark and ancient woods are some of the most dangerous monsters known to man."),
    (2, "Drowner", drowner_blob, "Necrophage", 1, "Drowners look like waterlogged corpses, their blue-green skin slick with slime and reeking of rot. Many believe they’re born from those who drown in shallow waters — lost travelers, careless swimmers, or drunk peasants who stray too far into the marsh."),
    (3, "Ekimmara", ekimmara_blob, "Vampire", 3, "Like other vampires, ekimmaras are not, despite what village gossips might say, undead humans. They are instead post-Conjunction monsters who have no particular feelings about garlic, holy water or religious symbols."),
    (4, "Fiend", fiend_blob, "Relict", 3, "Fiends are walking mountains of muscle capped with horned, tooth-filled heads. Like their rarer cousins, bumbakvetches, they live in thick forests, swamps and bogs. When possible they avoid humans, but when not possible, they kill them, and without much difficulty."),
    (5, "Foglet", foglet_blob, "Necrophage", 2, "Fog conceals many dangers, but none worse than foglets — monsters that dwell within it. With claws like Zerrikanian blades and the power to deceive and disorient, they often need not strike. Instead, they drive victims mad or lost in the mire, waiting for them to sink beneath the bog."),
    (6, "Ghoul", ghoul_blob, "Necrophage", 1, "Ghouls and graveirs are hard to describe. In part, they resemble humans - yet on the whole, they are the utter negation of all that is human. Though they have arms and legs like men, they walk on all fours like dogs or badgers. Though they have eerily familiar faces, one searches them in vain for any sign of sentiment, reason or even a spark of consciousness. They are driven by one thing and one thing only: an insatiable craving for human flesh."),
    (7, "Harpy", harpy_blob, "Hybrid", 1, "It is hard to say what is most repulsive about harpies and their cousins, the shishigas: their hideous appearance, the overwhelming stench of rot and bird excrement that clings to them or their bloodcurdling screech. Suffice it to say that even rats, who dwell happily among the rankest fecal matter and rotten waste, give their nests wide berth."),
    (8, "Leshen", leshen_blob, "Relict", 3, "Leshens dwell in dense, primeval woods. Fiercely territorial creatures, they hunt with stealth and cunning as their only companions. They use their inborn magic to control the plants and animals within their territory – and so, when stalking them, half the battle is merely getting near enough to strike. Leshens old enough to earn the appellation 'ancient' wield advanced skills and tactics that make them particularly dangerous."),
    (9, "Nekker", nekker_blob, "Ogroid", 1, "A lone nekker is harmless. Five are dangerous. Ten can kill even a veteran monster slayer. Particularly troublesome are the larger, stronger individuals known as warriors, as well as the rare breed of nekkers known as phoocas."),
    (10, "Noonwraith", noonwraith_blob, "Specter", 2, "On scorching summer days, noonwraiths appear — ghostly women in white who died violently before their weddings. Consumed by rage, they wander fields seeking their lost lovers or rivals, killing any who cross their path. Bound to objects of deep emotion, such as a ring or torn veil, these spirits should be avoided — never touched."),
    (11, "Water Hag", water_hag_blob, "Necrophage", 2, "Some say water hags disguise themselves as helpless old women to lure travelers into their swamp shacks. In truth, their lairs reek of rot and sludge, and their own corpsesque bodies — tall, warty, and stinking of fish — betray them. Bony spines jut from their backs, seaweed hair hangs in clumps, and claws fit for a werewolf complete their monstrous form."),
    (12, "Werewolf", werewolf_blob, "Cursed One", 2, "Neither animal, nor man, the Werewolf takes the worst from both species: the bloodlust and primal nature of a wolf, and the ruthlessness and cruelty of a human. One becomes a Werewolf as a result of a curse thrown by a witch -- the change itself is uncontrollable and unwilling. A man who transforms back to his human form can't usually remember the atrocious acts committed as a werewolf."),
    (13, "Wyvern", wyvern_blob, "Draconid", 2, "Wyverns are often mistaken for dragons, and, though they are much smaller than their more famous kin and do not breathe fire, they are likewise extremely dangerous monsters. Especially feared are the so-called royal wyverns who, like their namesake monarchs, are exceptionally ornery and extremely deadly.")
)

#create product table
sql_create_product = '''
CREATE TABLE product (
    id INTEGER PRIMARY KEY,
    name TEXT,
    image BLOB,
    description TEXT,
    price INTEGER,
    stock INTEGER,
    discount INTEGER
);
'''

#create product blobs
black_blood_blob = convert_image_to_blob("assets/product/black_blood.png")
dimeritium_bomb_blob = convert_image_to_blob("assets/product/dimeritium_bomb.png")
dragons_dream_blob = convert_image_to_blob("assets/product/dragons_dream.png")
petris_philter_blob = convert_image_to_blob("assets/product/petris_philter.png")
swallow_blob = convert_image_to_blob("assets/product/swallow.png")
thunderbolt_blob = convert_image_to_blob("assets/product/thunderbolt.png")

#insert product data
sql_insert_product = "INSERT INTO product VALUES (?,?,?,?,?,?,?)"
product_values = (
    (1, "Black Blood", black_blood_blob, "Poison defense potion", 100, 150, 20),
    (2, "Dimeritium Bomb", dimeritium_bomb_blob, "Magic-blocking bomb", 80, 150, 0),
    (3, "Dragon's Dream", dragons_dream_blob, "Explosive gas bomb", 60, 150, 0),
    (4, "Petris' Philter", petris_philter_blob, "Potion for focus", 40, 150, 5),
    (5, "Swallow", swallow_blob, "Healing potion", 20, 150, 0),
    (6, "Thunderbolt", thunderbolt_blob, "Attack power potion", 50, 150, 5)
)

#create monarch table
sql_create_monarch = '''
CREATE TABLE IF NOT EXISTS monarch (
    id INTEGER PRIMARY KEY,
    name TEXT,
    image BLOB,
    kingdom TEXT,
    megascope_no INTEGER
);
'''

#create monarch blobs
bran_blob = convert_image_to_blob("assets/monarch/bran_tuirseach.png")
demavend_blob = convert_image_to_blob("assets/monarch/king_demavend_iii.png")
emhyr_blob = convert_image_to_blob("assets/monarch/emhyr_var_emreis.png")
foltest_blob = convert_image_to_blob("assets/monarch/king_foltest.png")
henselt_blob = convert_image_to_blob("assets/monarch/king_henselt.png")
radovid_blob = convert_image_to_blob("assets/monarch/king_radovid_v.png")

#insert monarch data
sql_insert_monarch = "INSERT INTO monarch VALUES (?,?,?,?,?)"
monarch_values = (
    (1, "King Bran Tuirseach", bran_blob, "Skellige", 201),
    (2, "King Demavend III", demavend_blob, "Aedirn", 202),
    (3, "Emhyr var Emreis", emhyr_blob, "Nilfgaard", 203),
    (4, "King Foltest", foltest_blob, "Temeria", 204),
    (5, "King Henselt", henselt_blob, "Kaedwen", 205),
    (6, "King Radovid V", radovid_blob, "Redania", 206)
)

#create purchase table
sql_create_purchase = '''
CREATE TABLE purchase (
    id INTEGER PRIMARY KEY,
    monarch_id INT,
    product_id INT,
    date TEXT,
    time TEXT,
    quantity INT,
    FOREIGN KEY (monarch_id) REFERENCES monarch(id),
    FOREIGN KEY (product_id) REFERENCES product(id)
);
'''

#insert purchase data
sql_insert_purchase = "INSERT INTO purchase VALUES (?,?,?,?,?,?)"
purchase_values = (
    (1, 1, 5, "1272-04-18", "09:30", 12),
    (2, 2, 2, "1272-05-03", "14:10", 18),
    (3, 3, 6, "1272-05-21", "07:45", 20),
    (4, 4, 3, "1272-06-02", "16:20", 10),
    (5, 5, 1, "1272-06-15", "11:05", 8),
    (6, 6, 5, "1272-06-28", "13:50", 22),
    (7, 3, 2, "1272-07-09", "10:15", 30),
    (8, 2, 6, "1272-07-25", "18:40", 26),
    (9, 4, 4, "1272-08-03", "08:25", 14),
    (10, 5, 3, "1272-08-19", "19:05", 16),
    (11, 1, 2, "1272-09-01", "12:00", 36),
    (12, 6, 1, "1272-09-14", "09:10", 6),
    (13, 3, 5, "1273-02-11", "15:45", 40),
    (14, 4, 6, "1273-03-02", "17:30", 28),
    (15, 2, 1, "1273-03-21", "10:00", 5),
    (16, 5, 2, "1273-04-08", "13:25", 48),
    (17, 1, 4, "1273-05-01", "09:55", 12),
    (18, 6, 3, "1273-05-18", "20:15", 24),
    (19, 2, 5, "1273-06-06", "07:20", 32),
    (20, 4, 1, "1273-06-22", "16:05", 9)
)

#create contract table
sql_create_contract = '''
CREATE TABLE IF NOT EXISTS contract (
    id INTEGER PRIMARY KEY,
    monster_id INT,
    witcher_id INT,
    monarch_id INT,
    reward_amount INT,
    date TEXT,
    time TEXT,
    contract_complete BOOLEAN,
    FOREIGN KEY (monster_id) REFERENCES monster(id),
    FOREIGN KEY (witcher_id) REFERENCES witcher(id),
    FOREIGN KEY (monarch_id) REFERENCES monarch(id)
);
'''

sql_insert_contract = "INSERT INTO contract VALUES (?,?,?,?,?,?,?,?)"

contract_values = (
    (1,  2, 1, 1, 110, "1272-04-20", "08:45", True),
    (2,  6, 3, 2, 105, "1272-05-02", "11:10", True),
    (3,  7, 2, 3, 115, "1272-05-18", "13:55", True),
    (4,  9, 4, 4, 100, "1272-06-05", "10:25", True),
    (5,  5, 1, 6, 160, "1272-06-19", "15:40", True),
    (6, 10, 3, 1, 155, "1272-07-03", "09:15", True),
    (7, 11, 2, 2, 150, "1272-07-21", "14:05", False),
    (8, 12, 5, 3, 175, "1272-08-02", "16:50", True),
    (9, 13, 4, 4, 165, "1272-08-17", "18:30", True),
    (10, 1, 1, 5, 200, "1272-09-10", "07:40", True),
    (11, 3, 1, 1, 210, "1272-09-28", "12:20", True),
    (12, 4, 3, 2, 220, "1273-02-15", "17:10", True),
    (13, 8, 5, 3, 205, "1273-03-04", "20:45", True),
    (14, 6, 1, 6, 115, "1272-04-25", "10:20", True),
    (15, 7, 5, 1, 125, "1272-05-07", "09:05", False),
    (16, 9, 1, 2, 110, "1272-05-26", "14:50", True),
    (17, 2, 2, 3, 120, "1272-06-10", "11:15", True),
    (18, 11, 3, 1, 155, "1272-06-28", "16:35", True),
    (19, 12, 4, 2, 175, "1272-07-12", "18:25", False),
    (20, 5, 5, 3, 160, "1272-07-27", "08:10", True),
    (21, 13, 1, 6, 180, "1272-08-11", "15:20", True),
    (22, 1, 3, 1, 205, "1272-08-25", "19:00", True),
    (23, 3, 3, 2, 210, "1272-09-12", "20:35", True),
    (24, 4, 4, 3, 200, "1272-09-30", "07:25", True),
    (25, 8, 5, 6, 220, "1273-02-05", "13:40", True),
    (26, 6, 1, 1, 105, "1272-04-18", "09:50", True),
    (27, 7, 2, 2, 115, "1272-05-04", "17:15", True),
    (28, 9, 3, 3, 120, "1272-05-22", "10:05", True),
    (29, 2, 4, 4, 110, "1272-06-02", "12:30", True),
    (30, 5, 5, 5, 150, "1272-06-16", "14:40", True),
    (31, 10, 1, 6, 160, "1272-06-29", "11:25", True),
    (32, 11, 2, 1, 170, "1272-07-14", "13:50", False),
    (33, 12, 3, 2, 175, "1272-07-30", "08:35", True),
    (34, 13, 1, 3, 185, "1272-08-13", "18:15", True),
    (35, 1, 5, 1, 210, "1272-08-27", "20:20", True),
    (36, 3, 1, 2, 215, "1272-09-08", "09:45", True),
    (37, 4, 3, 3, 195, "1272-09-19", "15:10", True),
    (38, 8, 3, 6, 200, "1273-03-02", "12:05", True),
    (39, 6, 4, 1, 110, "1272-04-22", "16:30", True),
    (40, 7, 5, 2, 120, "1272-05-06", "07:55", True),
    (41, 9, 1, 3, 115, "1272-05-24", "19:20", True),
    (42, 2, 2, 6, 105, "1272-06-06", "17:40", False),
    (43, 11, 3, 1, 170, "1272-06-22", "08:25", True),
    (44, 12, 3, 2, 185, "1272-07-05", "14:15", True),
    (45, 5, 5, 3, 165, "1272-07-19", "10:10", True),
    (46, 13, 1, 6, 190, "1272-08-01", "12:55", True),
    (47, 1, 5, 1, 205, "1272-08-16", "18:50", False),
    (48, 3, 3, 2, 215, "1272-08-29", "09:35", True),
    (49, 4, 4, 3, 195, "1272-09-14", "20:05", True),
    (50, 8, 5, 5, 200, "1272-09-26", "13:15", True),
    (51, 6, 1, 1, 115, "1272-04-28", "11:40", True),
    (52, 7, 2, 2, 110, "1272-05-10", "08:30", False)
)

#create database
def create_database():
    if os.path.exists("kaer_morhen.db"):
        print("The database kaer_morhen.db already exists")
    else:
        sql_commit(sql_create_witcher)
        sql_commit(sql_insert_witcher, witcher_values)
        sql_commit(sql_create_monster)
        sql_commit(sql_insert_monster, monster_values)
        sql_commit(sql_create_product)
        sql_commit(sql_insert_product, product_values)
        sql_commit(sql_create_monarch)
        sql_commit(sql_insert_monarch, monarch_values)
        sql_commit(sql_create_purchase)
        sql_commit(sql_insert_purchase, purchase_values)
        sql_commit(sql_create_contract)
        sql_commit(sql_insert_contract, contract_values)
        print("kaer_morhen.db created")
