from custom_functions import sql_fetch

def most_contracts_by_witcher():
    """Displays a table of witchers with contract count (desc)"""

    # Execute a query
    sql_query = '''
    SELECT
        contract.witcher_id,
        witcher.name,
        COUNT(contract.witcher_id)
    FROM contract
    INNER JOIN witcher ON witcher.id = contract.witcher_id
    WHERE contract.contract_complete = 1
    GROUP BY contract.witcher_id
    ORDER BY COUNT(contract.witcher_id) DESC;
    '''
    sql_result = sql_fetch(sql_query)

    # Display table header
    print(f' ID | Witcher              | Contracts ')
    print(f'-----------------------------------------')

    # Display table rows
    for row in sql_result:
        print(f' {row[0]:>2} | {row[1]:<20} | {row[2]:<9} ')

    # Display table footer
    print(f'-----------------------------------------')

def most_purchased_products():
    """Displays a table of products with total quantity sold (desc)"""

    # Execute a query
    sql_query = '''
    SELECT
        purchase.product_id,
        product.name,
        SUM(purchase.quantity)
    FROM purchase
    INNER JOIN product ON product.id = purchase.product_id
    GROUP BY purchase.product_id
    ORDER BY SUM(purchase.quantity) DESC;
    '''
    sql_result = sql_fetch(sql_query)

    # Display table header
    print(f' ID | Product                   | Sold  ')
    print(f'------------------------------------------')

    # Display table rows
    for row in sql_result:
        print(f' {row[0]:>2} | {row[1]:<25} | {row[2]:<5} ')

    # Display table footer
    print(f'------------------------------------------')

def monarch_spend():
    """Displays a table of monarchs with total spend on products (desc)"""

    # Execute a query
    sql_query = '''
    SELECT
        purchase.monarch_id,
        monarch.name,
        SUM((product.price - product.discount) * purchase.quantity)
    FROM purchase
    INNER JOIN product ON product.id = purchase.product_id
    INNER JOIN monarch ON monarch.id = purchase.monarch_id
    GROUP BY purchase.monarch_id
    ORDER BY SUM((product.price - product.discount) * purchase.quantity) DESC;
    '''
    sql_result = sql_fetch(sql_query)

    # Display table header
    print(f' ID | Monarch              | Total Spend     ')
    print(f'-----------------------------------------')

    # Display table rows
    for row in sql_result:
        print(f' {row[0]:>2} | {row[1]:<20} | {row[2]:<14} ')

    # Display table footer
    print(f'-----------------------------------------')

def witcher_earnings():
    """Displays a table of witchers with total earnings (desc)"""

    sql_query = '''
    SELECT
        contract.witcher_id,
        witcher.name,
        SUM(contract.reward_amount)
    FROM contract
    INNER JOIN witcher ON witcher.id = contract.witcher_id
    WHERE contract.contract_complete = 1
    GROUP BY contract.witcher_id
    ORDER BY SUM(contract.reward_amount) DESC;
    '''
    sql_result = sql_fetch(sql_query)

    # Display table header
    print(f' ID | Witcher              | Earnings   ')
    print(f'--------------------------------------')

    # Display rows
    for row in sql_result:
        print(f' {row[0]:>2} | {row[1]:<20} | {row[2]:<5} ')

    # Footer
    print(f'--------------------------------------')

def current_contracts():
    """Displays contracts not yet complete"""

    sql_query = '''
    SELECT
        contract.id,
        witcher.name,
        monster.name,
        monarch.name,
        contract.date,
        contract.time,
        contract.reward_amount
    FROM contract
    INNER JOIN witcher ON witcher.id = contract.witcher_id
    INNER JOIN monster ON monster.id = contract.monster_id
    INNER JOIN monarch ON monarch.id = contract.monarch_id
    WHERE contract.contract_complete = 0
    ORDER BY contract.date, contract.time;
    '''
    sql_result = sql_fetch(sql_query)

    # Display table header
    print(f' ID | Witcher              | Monster         | Monarch              | Date       | Time  | Reward ')
    print(f'--------------------------------------------------------------------------------------------------')

    # Display rows
    for row in sql_result:
        print(f' {row[0]:>2} | {row[1]:<20} | {row[2]:<15} | {row[3]:<20} | {row[4]} | {row[5]:<5} | {row[6]:<6} ')

    # Footer
    print(f'--------------------------------------------------------------------------------------------------')

def most_killed_monsters():

    """Displays a table of monsters with kill count (desc)"""

    # Execute a query
    sql_query = '''
    SELECT
        contract.monster_id,
        monster.name,
        COUNT(contract.monster_id)
    FROM contract
    INNER JOIN monster ON monster.id = contract.monster_id
    WHERE contract.contract_complete = 1
    GROUP BY contract.monster_id
    ORDER BY COUNT(contract.monster_id) DESC;
    '''
    sql_result = sql_fetch(sql_query)

    # Display table header
    print(f' ID | Monster         | Kills ')
    print(f'------------------------------')

    # Display table rows
    for row in sql_result:
        print(f' {row[0]:>2} | {row[1]:<15} | {row[2]:<5} ')

    # Display table footer
    print(f'------------------------------')

