from custom_functions import sql_fetch, sql_commit
from custom_functions import ask_for_id, ask_for_image, ask_for_int, convert_image_to_blob, ask_for_megascope_no, ask_for_string

# witcher_menu = '''
# (1) List witchers
# (2) Add witcher
# (3) Remove witcher
# (4) Update witcher details
# '''

update_witcher_menu = '''
(1) Name
(2) Image
(3) School
(4) Megascope number
'''

#(1)list witchers
def list_witcher():
    """Lists witchers"""
    
    sql_query = 'SELECT * FROM witcher;'
    sql_result = sql_fetch(sql_query)

    # Display header
    print(f'ID | Name{" "*15}  | School{" "*10}     | Megascope_no')
    print('-'*64)

    # Display rows (id, name, school, megascope_no)
    for row in sql_result:
        print(f'{row[0]:<3}| {row[1]:<20} | {row[3]:<20} | {row[4]}')
    print('-'*64)

#(2)add witcher
def add_witcher():
    """Adds a witcher"""

    witcher_id = ask_for_id('witcher', False)
    name = ask_for_string('witcher name')
    temp = ask_for_image('image path')
    school = ask_for_string('witcher school')
    megascope_no = ask_for_megascope_no('megascope number')
    image = convert_image_to_blob(temp)

    sql_query = 'INSERT INTO witcher VALUES (?,?,?,?,?);'
    sql_commit(sql_query, (witcher_id,
                           name,
                           image,
                           school,
                           megascope_no))

    print(f'SUCCESS: Witcher {name} added')

#(3)remove witcher
def remove_witcher():
    """Removes a witcher"""

    witcher_id = ask_for_id('witcher', True)

    sql_query = 'SELECT * FROM witcher WHERE id = ?;'
    sql_result = sql_fetch(sql_query, witcher_id)
    name = sql_result[0][1]

    check = input(f'Are you sure you want to remove {name}? (Y/N): ')
    if check.upper() == 'Y':
        sql_query = 'DELETE FROM witcher WHERE id = ?;'
        sql_commit(sql_query, witcher_id)
        print(f'SUCCESS: Witcher {name} removed')
    else:
        print(f'CANCELLED: Witcher {name} not removed')

#(4)update witcher
def update_witcher():
    """Updates witcher details"""

    witcher_id = ask_for_id('witcher', True)

    while True:
        print(update_witcher_menu)
        selection = input('Select an attribute to update: ')

        if selection == '1':
            sql_query = 'UPDATE witcher SET name = ? WHERE id = ?;'
            update_value = ask_for_string('new name')
            break
        elif selection == '2':
            sql_query = 'UPDATE witcher SET image = ? WHERE id = ?;'
            temp = ask_for_image('image path')
            update_value = convert_image_to_blob(temp)
            break
        elif selection == '3':
            sql_query = 'UPDATE witcher SET school = ? WHERE id = ?;'
            update_value = ask_for_string('new school')
            break
        elif selection == '4':
            sql_query = 'UPDATE witcher SET megascope_no = ? WHERE id = ?;'
            update_value = ask_for_megascope_no('new megascope number')
            break
        else:
            print(f'ERROR: "{selection}" is invalid, please try again')

    sql_commit(sql_query, (update_value, witcher_id))
    print(f'SUCCESS: Witcher (id:{witcher_id}) updated')

def list_witcher_short():
    """Lists just ID and name of witcher"""
    
    sql_query = 'SELECT * FROM witcher;'
    sql_result = sql_fetch(sql_query)

    # Display header
    print(f'ID | Name{" "*15}')
    print('-'*21)

    # Display rows (id, name, school, megascope_no)
    for row in sql_result:
        print(f'{row[0]:<3}| {row[1]:<20}')
    print('-'*21)
