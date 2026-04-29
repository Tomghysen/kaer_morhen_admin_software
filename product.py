from custom_functions import sql_fetch, sql_commit
from custom_functions import ask_for_id, ask_for_image, ask_for_int, ask_for_real, convert_image_to_blob, ask_for_string

# product_menu = '''
# (1) List products
# (2) Add product
# (3) Remove product
# (4) Update product
# (5) Send marketing email
# (6) Go back
# '''

update_product_menu = '''
(1) Name
(2) Image
(3) Description
(4) Stock
(5) Price
(6) Discount
'''

#(1)list products
def list_product():
    """Lists products"""

    sql_query = 'SELECT * FROM product;'
    sql_result = sql_fetch(sql_query)

    # Display header
    print(f'ID | Name{" "*16} | Description               | Stock | Price | Discount')
    print('-'*81)

    # Display rows (id, name, description, price, stock, discount)
    for row in sql_result:
        print(f'{row[0]:<3}| {row[1]:<20} | {row[3]:<25} | {row[5]:<5} | {row[4]:<5} | {row[6]}')
    print('-'*81)

#(2)add product
def add_product():
    """Adds a product"""

    product_id = ask_for_id('product', False)
    name = ask_for_string('product name')
    temp = ask_for_image('image path')
    description = input('Enter description: ')
    price = ask_for_int('price')
    stock = ask_for_int('stock')
    discount = ask_for_int('discount')
    image = convert_image_to_blob(temp)

    sql_query = 'INSERT INTO product VALUES (?,?,?,?,?,?,?);'
    sql_commit(sql_query, (product_id,
                           name,
                           image,
                           description,
                           price,
                           stock,
                           discount))

    print(f'SUCCESS: Product {name} added')

#(3)remove product
def remove_product():
    """Removes a product"""

    product_id = ask_for_id('product', True)

    sql_query = 'SELECT * FROM product WHERE id = ?;'
    sql_result = sql_fetch(sql_query, (product_id,))
    name = sql_result[0][1]

    check = input(f'Are you sure you want to remove {name}? (Y/N): ')
    if check.upper() == 'Y':
        sql_query = 'DELETE FROM product WHERE id = ?;'
        sql_commit(sql_query, (product_id,))
        print(f'SUCCESS: Product {name} removed')
    else:
        print(f'CANCELLED: Product {name} not removed')

#(4)update product
def update_product():
    """Updates product details"""

    product_id = ask_for_id('product', True)

    while True:
        print(update_product_menu)
        selection = input('Select an attribute to update: ')

        if selection == '1':
            sql_query = 'UPDATE product SET name = ? WHERE id = ?;'
            update_value = ask_for_string('new name')
            break
        elif selection == '2':
            sql_query = 'UPDATE product SET image = ? WHERE id = ?;'
            temp = ask_for_image('image path')
            update_value = convert_image_to_blob(temp)
            break
        elif selection == '3':
            sql_query = 'UPDATE product SET description = ? WHERE id = ?;'
            update_value = input('Enter new description: ')
            break
        elif selection == '5':
            sql_query = 'UPDATE product SET price = ? WHERE id = ?;'
            update_value = ask_for_int('price')
            break
        elif selection == '4':
            sql_query = 'UPDATE product SET stock = ? WHERE id = ?;'
            update_value = ask_for_int('stock')
            break
        elif selection == '6':
            sql_query = 'UPDATE product SET discount = ? WHERE id = ?;'
            update_value = ask_for_int('discount')
            break
        else:
            print(f'ERROR: "{selection}" is invalid, please try again')

    sql_commit(sql_query, (update_value, product_id))
    print(f'SUCCESS: Product (id:{product_id}) updated')

def list_product_short():
    """Lists just ID and name of products"""

    sql_query = 'SELECT * FROM product;'
    sql_result = sql_fetch(sql_query)

    # Display header
    print(f'ID | Name{" "*16}')
    print('-'*21)

    # Display rows (id, name, description, price, stock, discount)
    for row in sql_result:
        print(f'{row[0]:<3}| {row[1]:<20}')
    print('-'*21)