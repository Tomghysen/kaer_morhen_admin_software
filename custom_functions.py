import sqlite3
import decimal
import datetime
import os

def sql_commit(sql_statement, values=None):

    # create a database connection
    with sqlite3.connect('kaer_morhen.db') as conn:

        # create a cursor
        cursor = conn.cursor()

        # execute sql statement
        #   this code handles four different values formats
        if values is None:
            cursor.execute(sql_statement)
        else:
            if isinstance(values, tuple):
                if not isinstance(values[0], tuple):
                    values = (values,)
            else:
                values = ((values,),)
            for value in values:
                cursor.execute(sql_statement, value)
                     
        # commit the changes
        conn.commit()

def sql_fetch(sql_statement, values=None):

    # create a database connection
    with sqlite3.connect('kaer_morhen.db') as conn:

        # create a cursor
        cursor = conn.cursor()

        # execute sql statement
        #   this code handles three different values formats
        if values is None:
            cursor.execute(sql_statement)
        else:
            if not isinstance(values, tuple):
                values = (values,)
            cursor.execute(sql_statement, values)
 
        # fetch the results
        rows = cursor.fetchall()

    # return the results
    return rows

def convert_image_to_blob(filename):
    with open(filename, 'rb') as file:
        blobData = file.read()
    return blobData

def ask_for_id(table, id_should_exist):
    """Validates an ID supplied by the user
        * table: the name of the table in massage.db
        * id_should_exist: True for 'delete/update', False for 'add'
    """

    while True:

        # Ask for the ID number
        input_id = input(f'Enter {table} ID: ')

        # Check that the ID is an integer
        if input_id.isnumeric():
            input_id = int(input_id)
        else:
            print('ID must be an integer, try again')
            continue

        # Fetch the record from that table with the ID
        sql_query = f'SELECT * FROM {table} WHERE id = {input_id};'
        sql_result = sql_fetch(sql_query)

        # Check for existence of the ID
        if len(sql_result) == 0 and id_should_exist == True:
            print(f'ID {str(input_id)} does not exist, try again')
            continue
        elif len(sql_result) == 1 and id_should_exist == False:
            print(f'ID {str(input_id)} is already in use, try again')
            continue
        else:
            return input_id

def ask_for_real(caption):
    """Validates a real number supplied by the user
        * caption: the name of the column in the table
    """
    while True:

        # Ask for the real
        input_real = input(f'Enter {caption}: ')

        # Check that the input is a decimal
        try:
            decimal.Decimal(input_real)
            return float(input_real)
        except decimal.InvalidOperation:
            print('Must be a decimal number, try again')

def ask_for_int(caption):
    """Validates an integer supplied by the user
        * caption: the name of the column in the table
    """
    while True:

        # Ask for the integer
        input_int = input(f'Enter {caption}: ')

        # Check that the input is an integer
        if input_int.isnumeric():
            return int(input_int)
        else:
            print('Must be a whole number, try again')

def ask_for_date(caption):
    """Validates a date supplied by the user
        * caption: the name of the column in the table
    """
    while True:

        # Ask for the date
        input_date = input(f'Enter {caption}: ')

        # Check that the input is a date
        try:
            datetime.date.fromisoformat(input_date)
            return input_date
        except ValueError:
            print('Must be YYYY-MM-DD, try again')

#https://stackoverflow.com/questions/1322464/python-time-format-check?
def ask_for_time(caption):
    """Validates a time supplied by the user
        * caption: the name of the column in the table
    """
    while True:

        # Ask for the time
        input_time = input(f'Enter {caption} (HH:MM): ')

        # Check that the input is a time
        try:
            datetime.datetime.strptime(input_time, '%H:%M')
            if len(input_time) == 5:
                return input_time
            else:
                print('ERROR: Must be HH:MM, try again')
        except ValueError:
            print('ERROR: Must be HH:MM, try again')

def ask_for_image(caption):
    """Validates an image location supplied by the user
        * caption: the name of the column in the table
    """
    while True:

        # Ask for the image
        input_image = input(f'Enter {caption}: ')

        # Check that the image exists
        if os.path.exists(input_image):
            return input_image
        else:
            print('The file does not exist, try again') 

#https://www.geeksforgeeks.org/python/python-flatten-tuple-of-list-to-tuple/
#https://www.w3schools.com/sql/sql_union.asp
def ask_for_megascope_no(caption):
    """Validates a unique megascope number by the user
        * caption: the name of the column in the table
    """
    while True:

        #ask for the megascope number
        input_megascope_no = input(f'Enter {caption}: ')

        # Check that the ID is an integer
        if input_megascope_no.isnumeric() and len(input_megascope_no) == 3:
            input_megascope_no = int(input_megascope_no)
        else:
            print('ID must be a 3-digit integer, try again')
            continue

        #pull megascope numbers currently in db from witcher and monarch
        sql_query = '''
        SELECT monarch.megascope_no FROM monarch
        UNION
        SELECT witcher.megascope_no FROM witcher
        '''
        current_megascopes = sql_fetch(sql_query)

        #"flatten" tuple to become a list

        flat_current_megascopes = tuple(x for sublist in current_megascopes for x in sublist)

        if input_megascope_no in flat_current_megascopes:
            print("This megascope number is currently in use, try again")
        else:
            return input_megascope_no

#https://www.geeksforgeeks.org/python/python-string-isspace-method/
#https://www.w3schools.com/python/ref_string_isalpha.asp
def ask_for_string(caption):

    """Validates a string supplied by the user contains characters and spaces only
        * caption: the name of the column in the table
    """
    while True:

        # Ask for the string
        input_string = input(f'Enter {caption}: ')

        # Check that the input is a char or a space
        if all(x.isalpha() or x.isspace() for x in input_string):
            return input_string
        else:
            print('Must be a string containing characters and spaces only, try again')
