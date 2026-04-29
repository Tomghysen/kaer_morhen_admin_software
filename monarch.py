from custom_functions import sql_fetch, sql_commit
from custom_functions import ask_for_id, ask_for_image, ask_for_int, convert_image_to_blob, ask_for_megascope_no, ask_for_string

# monarch_menu = '''
# (1) List monarchs
# (2) Add monarch
# (3) Remove monarch
# (4) Update monarch details
# '''

update_monarch_menu = '''
(1) Name
(2) Image
(3) Kingdom
(4) Megascope number
'''

#(1)list monarchs
def list_monarch():
    """Lists monarchs"""
    
    sql_query = 'SELECT * FROM monarch;'
    sql_result = sql_fetch(sql_query)

    # Display header
    print(f'ID | Name{" "*15}  | Kingdom{" "*10}    | Megascope_no')
    print('-'*64)

    # Display rows (id, name, kingdom, megascope_no)
    for row in sql_result:
        print(f'{row[0]:<3}| {row[1]:<20} | {row[3]:<20} | {row[4]}')
    print('-'*64)

#(2)add monarch
def add_monarch():
    """Adds a monarch"""

    monarch_id = ask_for_id('monarch', False)
    name = ask_for_string('monarch name')
    temp = ask_for_image('image path')
    kingdom = ask_for_string('kingdom')
    megascope_no = ask_for_megascope_no('megascope number')
    image = convert_image_to_blob(temp)

    sql_query = 'INSERT INTO monarch VALUES (?,?,?,?,?);'
    sql_commit(sql_query, (monarch_id,
                           name,
                           image,
                           kingdom,
                           megascope_no))

    print(f'SUCCESS: Monarch {name} added')

#(3)remove monarch
def remove_monarch():
    """Removes a monarch"""

    monarch_id = ask_for_id('monarch', True)

    sql_query = 'SELECT * FROM monarch WHERE id = ?;'
    sql_result = sql_fetch(sql_query, monarch_id)
    name = sql_result[0][1]

    check = input(f'Are you sure you want to remove {name}? (Y/N): ')
    if check.upper() == 'Y':
        sql_query = 'DELETE FROM monarch WHERE id = ?;'
        sql_commit(sql_query, monarch_id)
        print(f'SUCCESS: Monarch {name} removed')
    else:
        print(f'CANCELLED: Monarch {name} not removed')

#(4)update monarch
def update_monarch():
    """Updates monarch details"""

    monarch_id = ask_for_id('monarch', True)

    while True:
        print(update_monarch_menu)
        selection = input('Select an attribute to update: ')

        if selection == '1':
            sql_query = 'UPDATE monarch SET name = ? WHERE id = ?;'
            update_value = ask_for_string('new name')
            break
        elif selection == '2':
            sql_query = 'UPDATE monarch SET image = ? WHERE id = ?;'
            temp = ask_for_image('imagine path')
            update_value = convert_image_to_blob(temp)
            break
        elif selection == '3':
            sql_query = 'UPDATE monarch SET kingdom = ? WHERE id = ?;'
            update_value = ask_for_string('new kingdom')
            break
        elif selection == '4':
            sql_query = 'UPDATE monarch SET megascope_no = ? WHERE id = ?;'
            update_value = ask_for_megascope_no('new megascope number')
            break
        else:
            print(f'ERROR: "{selection}" is invalid, please try again')

    sql_commit(sql_query, (update_value, monarch_id))
    print(f'SUCCESS: Monarch (id:{monarch_id}) updated')

def list_monarch_short():
    """Lists just ID and name of monarchs"""
    
    sql_query = 'SELECT * FROM monarch;'
    sql_result = sql_fetch(sql_query)

    # Display header
    print(f'ID | Name{" "*15}')
    print('-'*25)

    # Display rows (id, name, kingdom, megascope_no)
    for row in sql_result:
        print(f'{row[0]:<3}| {row[1]:<20}')
    print('-'*25)
