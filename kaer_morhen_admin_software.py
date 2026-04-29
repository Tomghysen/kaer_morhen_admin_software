from create_database import create_database
#https://www.geeksforgeeks.org/python/getpass-and-getuser-in-python-password-without-echo/
from getpass import getpass
import keyring
import witcher, monarch, monster, product, purchase, contract, analysis, email_functions

main_menu = '''
(1) Create database
(2) Manage witchers
(3) Manage monarchs
(4) Manage monsters
(5) Manage products
(6) Manage contracts
(7) Manage purchases
(8) Reports and analysis
(9) Exit application
'''

witcher_menu = '''
(1) List witchers
(2) Add witcher
(3) Remove witcher
(4) Update witcher details
(5) Go back
'''
monarch_menu = '''
(1) List monarchs
(2) Add monarch
(3) Remove monarch
(4) Update monarch details
(5) Go back
'''
monster_menu = '''
(1) List monsters
(2) Add monster
(3) Remove monster
(4) Update monster details
(5) Go back
'''
product_menu = '''
(1) List products
(2) Add product
(3) Remove product
(4) Update product
(5) Send marketing message
(6) Go back
'''
contract_menu = '''
(1) List contract
(2) Add contract
(3) Remove contract
(4) Update contract
(5) Send contract creation/completion message
(6) Go back
'''
purchases_menu = '''
(1) List purchases
(2) Add purchase
(3) Remove purchase
(4) Update purchase
(5) Send purchase receipt message
(6) Go back
'''
reports_menu = '''
(1) List of witcher earnings
(2) List of monarchs with greatest spending on products
(3) List of open contracts
(4) List of most contracts completed by witcher
(5) List of most purchased products
(6) List of most frequently killed monsters
(7) Send Monster of the Week message
(8) Go back
'''

def run_main_menu():
    
    print("Welcome to Kaer Morhen admin software.")

    while True:
        print(main_menu)
        selection = input("Make a selection: ")

        #(1)create database
        if selection == "1":
            create_database()

        #(2)manage witchers
        elif selection == "2":
            while True:
                print(witcher_menu)
                selection = input("Make a selection: ")
                if selection == "1":
                    witcher.list_witcher()
                elif selection == "2":
                    witcher.add_witcher()
                elif selection == "3":
                    witcher.remove_witcher()
                elif selection == "4":
                    witcher.update_witcher()
                elif selection == "5":
                    break
                else:
                    print(f'Error: "{selection}" is not a valid selection')

        #(3)manage monarchs
        elif selection == "3":
            while True:
                print(monarch_menu)
                selection = input("Make a selection: ")
                if selection == "1":
                    monarch.list_monarch()
                elif selection == "2":
                    monarch.add_monarch()
                elif selection == "3":
                    monarch.remove_monarch()
                elif selection == "4":
                    monarch.update_monarch()
                elif selection == "5":
                    break
                else:
                    print(f'Error: "{selection}" is not a valid selection')

        #(4)manage monsters
        elif selection == "4":
            while True:
                print(monster_menu)
                selection = input("Make a selection: ")
                if selection == "1":
                    monster.list_monster()
                elif selection == "2":
                    monster.add_monster()
                elif selection == "3":
                    monster.remove_monster()
                elif selection == "4":
                    monster.update_monster()
                elif selection == "5":
                    break
                else:
                    print(f'Error: "{selection}" is not a valid selection')

        #(5)manage products
        elif selection == "5":
            while True:
                print(product_menu)
                selection = input("Make a selection: ")
                if selection == "1":
                    product.list_product()
                elif selection == "2":
                    product.add_product()
                elif selection == "3":
                    product.remove_product()
                elif selection == "4":
                    product.update_product()
                elif selection == "5":
                    email_functions.send_marketing_email()
                elif selection == "6":
                    break
                else:
                    print(f'Error: "{selection}" is not a valid selection')

        #(6)manage contracts
        elif selection == "6":
            while True:
                print(contract_menu)
                selection = input("Make a selection: ")
                if selection == "1":
                    contract.list_contract()
                elif selection == "2":
                    contract.add_contract()
                elif selection == "3":
                    contract.remove_contract()
                elif selection == "4":
                    contract.update_contract()
                elif selection == "5":
                    email_functions.send_contract_email()
                elif selection == "6":
                    break
                else:
                    print(f'Error: "{selection}" is not a valid selection')

        #(7)manage purchases
        elif selection == "7":
            while True:
                print(purchases_menu)
                selection = input("Make a selection: ")
                if selection == "1":
                    purchase.list_purchase()
                elif selection == "2":
                    purchase.add_purchase()
                elif selection == "3":
                    purchase.remove_purchase()
                elif selection == "4":
                    purchase.update_purchase()
                elif selection == "5":
                    email_functions.send_purchase_receipt()
                elif selection == "6":
                    break
                else:
                    print(f'Error: "{selection}" is not a valid selection')

        #(8)reports and analysis
        elif selection == "8":
            while True:
                print(reports_menu)
                selection = input("Make a selection: ")
                if selection == "1":
                    analysis.witcher_earnings()
                elif selection == "2":
                    analysis.monarch_spend()
                elif selection == "3":
                    analysis.current_contracts()
                elif selection == "4":
                    analysis.most_contracts_by_witcher()
                elif selection == "5": 
                    analysis.most_purchased_products()
                elif selection == "6": 
                    analysis.most_killed_monsters()
                elif selection == "7": 
                    email_functions.send_monster_weekly_email()            
                elif selection == "8":
                    break
                else:
                    print(f'Error: "{selection}" is not a valid selection')

        #(9)exit
        elif selection == "9":
            break

        else:
            print(f'Error: "{selection}" is not a valid selection')

    print("Closing Kaer Morhen admin software. Thank you.")

def authenticate_user():
    #https://pypi.org/project/keyring/
    #https://www.geeksforgeeks.org/python/storing-passwords-with-python-keyring/

    #set variables to pass to keyring function
    system = "kaermorhen"
    username = "username"

    #set counter for password attempts
    counter = 2
    
    #check is there is a password set for specified keyring system, username
    saved = keyring.get_password(system, username)
    if saved is None:
        print("No password set")
        #create new password
        password = getpass("Create a new password: ")
        keyring.set_password(system, username, password)
        print("Password saved.")
        return True

    else:
        #check is password is correct
        while counter >= 0:
            entered = getpass("Enter your password: ")
            if entered == saved:
                return True
            else:
                #if incorrect decrement counter
                print(f'Password is incorrect, {counter} attempts remaining.') 
                counter -= 1

        print('Closing software. Please contact Kaer Morhen IT services for assistance.')        
        return False

def main():
    if authenticate_user():
        run_main_menu()

if __name__ == '__main__':
    main()
