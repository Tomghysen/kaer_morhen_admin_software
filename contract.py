from custom_functions import sql_fetch, sql_commit
from custom_functions import ask_for_id, ask_for_date, ask_for_time, ask_for_real, ask_for_int
import monarch, witcher, monster

# contract_menu = '''
# (1) List contract
# (2) Add contract
# (3) Remove contract
# (4) Update contract
# (5) Send contract creation/completion message
# (6) Go back
# '''

# The update menu
update_contract_menu = '''
(1) Date
(2) Time
(3) Reward amount
(4) Contract complete
'''

# 1. List contracts
def list_contract():
    """Lists contracts"""

    # Execute SQL query
    sql_query = '''
    SELECT
        contract.id,
        monarch.name,
        witcher.name,
        monster.name,
        contract.date,
        contract.time,
        contract.reward_amount,
        contract.contract_complete
    FROM contract
    INNER JOIN monarch ON monarch.id = contract.monarch_id
    INNER JOIN witcher ON witcher.id = contract.witcher_id
    INNER JOIN monster ON monster.id = contract.monster_id;
    '''
    sql_result = sql_fetch(sql_query)

    # Display the header
    print(f' ID | Monarch{" "*8}      | Witcher{" "*8}      | Monster{" "*8}      | Date       | Time  | Reward | Complete?')
    print(f'{"-"*115}')

    # Display the result
    for row in sql_result:
        print(f'{row[0]:>3} | {row[1]:<20} | {row[2]:<20} | {row[3]:<20} | {row[4]} | {row[5]:<5} | {row[6]:<6} | {str(bool(row[7]))}')
    print(f'{"-"*115}')

# 2. Add contract
def add_contract():
    """Adds a contract"""

    # Ask for the contract details
    contract_id   = ask_for_id('contract', False)
    monarch.list_monarch_short()
    monarch_id    = ask_for_id('monarch', True)
    witcher.list_witcher_short()
    witcher_id    = ask_for_id('witcher', True)
    monster.list_monster_short()
    monster_id    = ask_for_id('monster', True)
    contract_date = ask_for_date('contract date')
    contract_time = ask_for_time('contract time')
    reward_amount = ask_for_int('reward amount')
    check = input('Is the contract complete? (Y/N): ')
    if check.upper() == 'Y':
        contract_complete = True
    else:
        contract_complete = False

    # Execute SQL query
    sql_query = 'INSERT INTO contract VALUES (?,?,?,?,?,?,?,?);'
    sql_commit(sql_query, (contract_id,
                           monster_id,
                           witcher_id,
                           monarch_id,
                           reward_amount,
                           contract_date,
                           contract_time,
                           contract_complete)
    )

    # Print a success message
    print(f'SUCCESS: Contract {contract_id} added')

# 3. Remove contract
def remove_contract():
    """Removes a contract"""

    # Ask for the contract id
    contract_id = ask_for_id('contract', True)

    # Execute SQL query to retrieve contract details
    sql_query = '''
    SELECT 
        monarch.name,
        witcher.name
    FROM contract
    INNER JOIN monarch ON contract.monarch_id = monarch.id
    INNER JOIN witcher ON contract.witcher_id = witcher.id
    WHERE contract.id = ?;
    '''
    sql_result = sql_fetch(sql_query, contract_id)

    # Ask user to confirm
    check = input(f'Are you sure that you want to remove the contract between {sql_result[0][0]} and {sql_result[0][1]}? (Y/N): ')
   
    # Remove the contract after confirmation
    if check.upper() == 'Y':
        sql_query = 'DELETE FROM contract WHERE id = ?;'
        sql_commit(sql_query, contract_id)
        print(f'SUCCESS: Contract {contract_id} removed')
    else:
        print(f'CANCELLED: Contract {contract_id} not removed')

# 4. Update contract
def update_contract():
    """Updates contract details"""

    # Ask for the contract id
    contract_id = ask_for_id('contract', True)

    while True:
       
        # Ask for attribute to update
        print(update_contract_menu)
        selection = input('Select an attribute to update: ')

        if selection == '1':
            sql_query = 'UPDATE contract SET date = ? WHERE id = ?;'
            update_value = ask_for_date('new contract date')
            break
        elif selection == '2':
            sql_query = 'UPDATE contract SET time = ? WHERE id = ?;'
            update_value = ask_for_time('new contract time')
            break
        elif selection == '3':
            sql_query = 'UPDATE contract SET reward_amount = ? WHERE id = ?;'
            update_value = ask_for_int('new reward amount')
            break
        elif selection == '4':
            sql_query = 'UPDATE contract SET contract_complete = ? WHERE id = ?;'
            check = input('Is the contract complete? (Y/N): ')
            if check.upper() == 'Y':
                update_value = True
            else:
                update_value = False
            break
        else:
            print(f'ERROR: "{selection}" is invalid, please try again')
   
    # Execute SQL query
    sql_commit(sql_query, (update_value, contract_id))
   
    # Print success
    print(f'SUCCESS: Contract ID:{contract_id} updated')