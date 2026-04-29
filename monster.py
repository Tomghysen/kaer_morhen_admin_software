from custom_functions import sql_fetch, sql_commit
from custom_functions import ask_for_id, ask_for_image, ask_for_int, convert_image_to_blob, ask_for_string

# monster_menu = '''
# (1) List monsters
# (2) Add monster
# (3) Remove monster
# (4) Update monster details
# '''

update_monster_menu = '''
(1) Name
(2) Image
(3) Type
(4) Difficulty level
(5) Monster description
'''

#(1)list monsters
def list_monster():
    """Lists monsters"""
    
    sql_query = 'SELECT * FROM monster;'
    sql_result = sql_fetch(sql_query)

    # Display header
    print(f'ID | Name{" "*15}  | Type{" "*10}       | Difficulty')
    print('-'*62)

    # Display rows (id, name, type, difficulty_level)
    for row in sql_result:
        print(f'{row[0]:<3}| {row[1]:<20} | {row[3]:<20} | {row[4]}')
    print('-'*62)

#(2)add monster
def add_monster():
    """Adds a monster"""

    monster_id = ask_for_id('monster', False)
    name = ask_for_string('monster name')
    temp = ask_for_image('image path')
    type = ask_for_string('type')
    difficulty_level = ask_for_int('difficulty level')
    image = convert_image_to_blob(temp)
    description = input('Enter description: ')

    sql_query = 'INSERT INTO monster VALUES (?,?,?,?,?,?);'
    sql_commit(sql_query, (monster_id,
                           name,
                           image,
                           type,
                           difficulty_level,
                           description))

    print(f'SUCCESS: Monster {name} added')

#(3)remove monster
def remove_monster():
    """Removes a monster"""

    monster_id = ask_for_id('monster', True)

    sql_query = 'SELECT * FROM monster WHERE id = ?;'
    sql_result = sql_fetch(sql_query, monster_id)
    name = sql_result[0][1]

    check = input(f'Are you sure you want to remove {name}? (Y/N): ')
    if check.upper() == 'Y':
        sql_query = 'DELETE FROM monster WHERE id = ?;'
        sql_commit(sql_query, monster_id)
        print(f'SUCCESS: Monster {name} removed')
    else:
        print(f'CANCELLED: Monster {name} not removed')

#(4)update monster
def update_monster():
    """Updates monster details"""

    monster_id = ask_for_id('monster', True)

    while True:
        print(update_monster_menu)
        selection = input('Select an attribute to update: ')

        if selection == '1':
            sql_query = 'UPDATE monster SET name = ? WHERE id = ?;'
            update_value = ask_for_string('new name')
            break
        elif selection == '2':
            sql_query = 'UPDATE monster SET image = ? WHERE id = ?;'
            temp = ask_for_image('imagine path')
            update_value = convert_image_to_blob(temp)
            break
        elif selection == '3':
            sql_query = 'UPDATE monster SET type = ? WHERE id = ?;'
            update_value = ask_for_string('new type')
            break
        elif selection == '4':
            sql_query = 'UPDATE monster SET difficulty_level = ? WHERE id = ?;'
            update_value = ask_for_int('new difficulty level')
            break
        elif selection == '5':
            sql_query = 'UPDATE monster SET description = ? WHERE id = ?;'
            update_value = input('Enter new description: ')
            break
        else:
            print(f'ERROR: "{selection}" is invalid, please try again')

    sql_commit(sql_query, (update_value, monster_id))
    print(f'SUCCESS: Monster (id:{monster_id}) updated')

def list_monster_short():
    """Lists just ID and name of monsters"""
    
    sql_query = 'SELECT * FROM monster;'
    sql_result = sql_fetch(sql_query)

    # Display header
    print(f'ID | Name{" "*15}')
    print('-'*16)

    # Display rows (id, name, type, difficulty_level)
    for row in sql_result:
        print(f'{row[0]:<3}| {row[1]:<20}')
    print('-'*16)
