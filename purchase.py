from custom_functions import sql_fetch, sql_commit
from custom_functions import ask_for_id, ask_for_date, ask_for_time, ask_for_int
import product, monarch

# purchases_menu = '''
# (1) List purchases
# (2) Add purchase
# (3) Remove purchase
# (4) Update purchase
# (5) Send purchase receipt email
# (6) Go back
# '''

# The update menu
update_purchase_menu = '''
(1) Date
(2) Time
(3) Quantity
'''
#(1)List purchase
def list_purchase():
    """Lists purchases"""

    # Execute SQL query
    sql_query = '''
    SELECT
        purchase.id,
        purchase.date,
        purchase.time,
        purchase.quantity,
        monarch.name,
        product.name,
        product.price,
        ((product.price - product.discount) * purchase.quantity)
    FROM purchase
    INNER JOIN monarch ON monarch.id = monarch_id
    INNER JOIN product ON product.id = product_id;'''
    sql_result = sql_fetch(sql_query)

    # Display the header
    print(f'ID | Date{' '*6} | Time{' '*1} | Monarch{' '*13} | Product name{' '*8} | Quant. | Price | Total')
    print(f'{'-'*96}')

    # Display the result (purchase id, purchase time, purchase quantity, client name, prodcut name, product price)
    for row in sql_result:
        print(f'{row[0]:<2} | {row[1]:<10} | {row[2]:<5} | {row[4]:<20} | {row[5]:<20} | {row[3]:<6} | {row[6]:<5} | {row[7]}')
    print(f'{'-'*96}')

#(2)Add purchase
def add_purchase():

    """Add a purchase"""

    # Ask for the purchase details (id, client_id, product_id, date, time, quantity)
    purchase_id = ask_for_id('purchase', False)
    monarch.list_monarch_short()
    monarch_id = ask_for_id('monarch', True)
    product.list_product_short()
    product_id = ask_for_id('product', True)
    purchase_date = ask_for_date('date')
    purchase_time = ask_for_time('time')
    while True:
       
        # Fetch the available quantity
        sql_query = 'SELECT * FROM product WHERE id = ?;'
        sql_result = sql_fetch(sql_query, (product_id,))
        available_quantity = sql_result[0][5]

        print(f'There are {available_quantity} in stock')

        # Check not zero
        if available_quantity == 0:
            print('ERROR: This product is out of stock')
            return

        # Ask for the purchase quantity
        purchase_quantity = ask_for_int('quantity')

        # Check availability
        if purchase_quantity <= available_quantity:
       
            # Update the stock level
            sql_query = 'UPDATE product SET stock = ? WHERE id = ?;'
            sql_commit(sql_query, (available_quantity - purchase_quantity, product_id))
       
            break
       
        else:
       
            # Print error message
            print('ERROR: There is insufficient stock available to create this purchase')
            return

    # Execute SQL query
    sql_query = 'INSERT INTO purchase VALUES (?,?,?,?,?,?);'
    sql_commit(sql_query, (purchase_id,
                           monarch_id,
                           product_id,
                           purchase_date,
                           purchase_time,
                           purchase_quantity)
    )

    # Print a success message
    print(f'SUCCESS: purchase ID:{purchase_id} added')

#(3)Remove purchase
def remove_purchase():
    """Removes a purchase"""

    # Ask for the purchase id
    purchase_id = ask_for_id('purchase', True)

    # Execute SQL query to retrieve purchase details
    sql_query = f'''
    SELECT 
    purchase.product_id,
    purchase.quantity,
    monarch.name,
    product.name
    FROM purchase
    INNER JOIN monarch ON purchase.monarch_id = monarch.id
    INNER JOIN product ON purchase.product_id = product.id
    WHERE purchase.id = ?;
    '''
    sql_result = sql_fetch(sql_query, (purchase_id,))
    purchase_product_id = sql_result[0][0]
    purchase_quantity = sql_result[0][1]
    monarch_name = sql_result [0][2]
    product_name = sql_result [0][3]
    
    # Ask user to confirm
    check = input(f'Are you sure that you want to remove the purchase made by {monarch_name} of the product {product_name}? (Y/N): ')
   
    # Remove the purchase after confirmation
    if check.upper() == 'Y':
            
        # Execute SQL query to retrieve product details
        sql_query = f'SELECT * FROM product WHERE id = ?;'
        sql_result = sql_fetch(sql_query, (purchase_product_id,))
        product_stock = sql_result[0][5]

        #restock the product
        restock_value = purchase_quantity + product_stock

        #update table
        sql_query = 'UPDATE product SET stock = ? WHERE id = ?;'
        sql_commit(sql_query, (restock_value, purchase_product_id))

        #delete purchase
        sql_query = f'DELETE FROM purchase WHERE id = ?;'
        sql_commit(sql_query, (purchase_id,))
        print(f'SUCCESS: Purchase {purchase_id} removed')
    else:
        print(f'CANCELLED: Purchase {purchase_id} not removed')

#(4)Update purchase
def update_purchase():
    """Updates purchase details"""

    # Ask for the purchase id
    purchase_id = ask_for_id('purchase', True)

    #pull purchase quantity data
    sql_query = f'SELECT * FROM purchase WHERE id = ?;'
    sql_result = sql_fetch(sql_query, (purchase_id,))
    product_id = sql_result[0][2]
    purchase_quantity = sql_result[0][5]

    #pull product quantity data
    sql_query = f'SELECT * FROM product WHERE id = ?;'
    sql_result = sql_fetch(sql_query, (product_id,))
    product_stock = sql_result [0][5]


    while True:
       
        # Ask for attribute to update
        print(update_purchase_menu)
        selection = input('Select an attribute to update: ')

        if selection == '1':
            sql_query = 'UPDATE purchase SET date = ? WHERE id = ?;'
            update_value = ask_for_date('new purchase date')
            break

        elif selection == '2':
            sql_query = 'UPDATE purchase SET time = ? WHERE id = ?;'
            update_value = ask_for_time('new purchase time')
            break

        elif selection == '3':
            sql_query = 'UPDATE purchase SET quantity = ? WHERE id = ?;'
            print(f"The current quantity for purchase ID:{purchase_id} is {purchase_quantity}")
            print(f'There are {product_stock} in stock')
            update_value = ask_for_int('new purchase quantity')
            
            #check to see if there is enough stock if you want to take it out 
            if update_value <= (product_stock + purchase_quantity):
            
                #find the difference between current stock and updated stock
                stock_change = purchase_quantity - update_value

                #update product table
                sql_query_product = 'UPDATE product SET stock = ? WHERE id = ?;'
                sql_commit(sql_query_product, ((product_stock + stock_change), product_id))
                break
            
            else:
                #if there is not enough stock to make update, return and bail out of function
                print("ERROR: There is insufficient stock available to update this purchase")
                return

        else:
            print(f'ERROR: "{selection}" is invalid, please try again')
   
    # Execute SQL query
    sql_commit(sql_query, (update_value, purchase_id))

    # Print success
    print(f'SUCCESS: purchase ID:{purchase_id} updated')
