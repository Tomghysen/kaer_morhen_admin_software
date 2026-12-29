from custom_functions import sql_fetch
from custom_functions import ask_for_id
import base64, webbrowser, os, random

# Make sure the output folder exists before any email is written
os.makedirs("html", exist_ok=True)

def send_purchase_receipt():
    """Prepares an HTML purchase receipt for sending"""

    # Ask for the purchase ID
    purchase_id = ask_for_id('purchase',True)

    # Execute SQL query to fetch the purchase record
    sql_query = '''
    SELECT
        purchase.id,
        purchase.date,
        purchase.time,
        purchase.quantity,
        product.name,
        product.description,
        product.image,
        product.price,
        monarch.name,
        monarch.megascope_no,
        product.discount,
        monarch.kingdom
    FROM purchase
    INNER JOIN product ON product.id = purchase.product_id
    INNER JOIN monarch ON monarch.id = purchase.monarch_id
    WHERE purchase.id = ?;
    '''
    sql_result = sql_fetch(sql_query, purchase_id)

    purchase_date = sql_result[0][1]
    purchase_time = sql_result[0][2]
    purchase_quantity = sql_result[0][3]
    product_name = sql_result[0][4]
    product_desc = sql_result[0][5]
    product_image = sql_result[0][6]
    product_price = sql_result[0][7]
    monarch_name = sql_result[0][8]
    monarch_mega = sql_result[0][9]
    product_discount = sql_result [0][10]
    monarch_kingdom = sql_result [0][11]

    total_purchase = purchase_quantity * (product_price - product_discount)
    price_after_discount = product_price - product_discount
   
    # Image processing
    base64_utf8_str = base64.b64encode(product_image).decode('utf-8')
    image_source = f'data:image/png;base64,{base64_utf8_str}'

    # Generate the HTML 'header'
    html_header = '''
<!DOCTYPE html>

<html>

  <head>
   
    <title>Purchase Receipt</title>

    <style>

    body {
      background-color: #e5ab182c;
    }
      
      p, a, strong {
        font-family: Georgia, 'Times New Roman', Times, serif;
        font-size: 1.2em;
        margin-top: 0;
      }

      h1 {
        font-family: "Old English Text MT", serif;
        font-size: 1.5em;
        font-weight: normal;
        margin-bottom: 0.5em;
      }

      h2 {
        font-family: "Old English Text MT", serif;
        font-size: 2em;
        font-weight: normal;
        margin-bottom: 0.5em;
      }

      .purchase-details,
      .product-details,
      .monarch-details {
        display: flex;
        flex-direction: row;
        justify-content: flex-start;
        align-items: center;
        column-gap: 20px;
        margin-bottom: 20px;
      }

      .purchase-details {
        padding: 20px;
        border: 1px solid black;
        background-color: rgb(255, 253, 245);
      }

      .product-details {
        padding: 20px;
        border: 1px solid black;
        background-color: rgb(255, 253, 245);
      }

      .monarch-details {
        padding: 20px;
        border: 1px solid black;
        background-color: rgb(255, 253, 245);
      }

      .product-image {
        flex: 1;
      }

      .product-image img {
        max-width: 100%;
      }

      .product-info {
        flex: 3;
      }

      .purchase-details p,
      .monarch-details p {
        margin: 0;
      }

    </style>
   
  </head>

  <body>
'''

    # Generate the HTML 'content'
    html_content = f'''
    <h1>Greetings {monarch_name},</h2>
    <p>Thank ye for your patronage...</p>

    <div class="purchase-details">
      <strong>Purchase details (ID:{purchase_id}):</strong>
      <p>Price: {price_after_discount} Crowns each</p>
      <p>Quantity: {purchase_quantity}</p>
      <p>Date: {purchase_date}</p>
      <p>Time: {purchase_time}</p>
      <p>Total: {total_purchase} Crowns</p>
    </div>

    <div class="product-details">
      <div class="product-image">
        <img src="{image_source}" alt="{product_name}">
      </div>
      <div class="product-info">
        <h2>{product_name}</h2>
        <p>{product_desc}</p>
      </div>
    </div>

    <div class="monarch-details">
      <strong>Your details:</strong>
      <p>{monarch_name} of {monarch_kingdom} </p>
      <p>Megascope number: {monarch_mega}</p>
    </div>

    <p>We thank ye,</p>
    <h1>Kaer Morhen</h1>
'''

    # Generate the HTML 'footer'
    html_footer = '''
  </body>

</html>
'''

    # Assemble an HTML file
    html_filename = f'{os.getcwd()}/html/purchase-receipt-{purchase_id}.html'

    # Write the HTML file to disk
    with open(html_filename, 'w') as f:
        f.write(html_header)
        f.write(html_content)
        f.write(html_footer)

    # Open the HTML file in a browser
    webbrowser.open(html_filename)

def send_marketing_email():

    # Execute SQL query
    sql_query = 'SELECT * FROM product;'
    sql_result = sql_fetch(sql_query)

    # Generate the HTML 'header'
    html_header = '''
<!DOCTYPE html>

<html>

  <head>
   
    <title>Matrix Massage Products</title>

<style>

    body {
      background-color: #e5ab182c;
    }
      
      p, a, strong {
        font-family: Georgia, 'Times New Roman', Times, serif;
        font-size: 1.2em;
        margin-top: 0;
      }

      h1 {
        font-family: "Old English Text MT", serif;
        font-size: 1.5em;
        font-weight: normal;
        margin-bottom: 0.5em;
      }

      h2 {
        font-family: "Old English Text MT", serif;
        font-size: 2em;
        font-weight: normal;
        margin-bottom: 0.5em;
      }

      .purchase-details,
      .product-details,
      .monarch-details {
        display: flex;
        flex-direction: row;
        justify-content: flex-start;
        align-items: center;
        column-gap: 20px;
        margin-bottom: 20px;
      }

      .purchase-details {
        padding: 20px;
        border: 1px solid black;
        background-color: rgb(255, 253, 245);
      }

      .product-details {
        padding: 20px;
        border: 1px solid black;
        background-color: rgb(255, 253, 245);
      }

      .monarch-details {
        padding: 20px;
        border: 1px solid black;
        background-color: rgb(255, 253, 245);
      }

      .product-image {
        flex: 1;
      }

      .product-image img {
        max-width: 100%;
      }

      .product-info {
        flex: 3;
      }

      .purchase-details p,
      .monarch-details p {
        margin: 0;
      }

    </style>
   
  </head>

  <body>
'''

    # Generate the HTML 'content'
    html_content = '''
    <h1>Greetings,</h1>
    <p>Cast your eyes upon our wares...</p>
'''
   
    # Generate the HTML for products
    for product in sql_result:
        #check if there is a discount for the product
        if product[6] > 0:
       
          # Image processing
          base64_utf8_str = base64.b64encode(product[2]).decode('utf-8')
          image_source = f'data:image/png;base64,{base64_utf8_str}'

          # Add the HTML for the product
          html_content = html_content + f'''
      <div class="product-details">
        <div class="product-image">
          <img src="{image_source}" alt="{product[3]}">
        </div>
        <div class="product-info">
          <h2>{product[1]}</h2>
          <p>{product[3]}</p>
          <p>{product[4]} Crowns <span class="product-discount">({product[6]} Crown discount)</span>
        </div>
      </div>
  '''
        else:
                      # Image processing
          base64_utf8_str = base64.b64encode(product[2]).decode('utf-8')
          image_source = f'data:image/png;base64,{base64_utf8_str}'

          # Add the HTML for the product
          html_content = html_content + f'''
      <div class="product-details">
        <div class="product-image">
          <img src="{image_source}" alt="{product[3]}">
        </div>
        <div class="product-info">
          <h2>{product[1]}</h2>
          <p>{product[3]}</p>
          <p>{product[4]} Crowns <span class="product-discount"></span>
        </div>
      </div>
  '''

    # Generate the HTML closing
    html_content = html_content + '''
    <p>We thank ye,</p>
    <h1>Kaer Morhen</h1>
'''

    # Generate the HTML 'footer'
    html_footer = '''
  </body>

</html>
'''

    # Assemble an HTML file
    html_filename = f'{os.getcwd()}/html/marketing-email.html'

    # Write the HTML file to disk
    with open(html_filename, 'w') as f:
        f.write(html_header)
        f.write(html_content)
        f.write(html_footer)

    # Open the HTML file in a browser
    webbrowser.open(html_filename)

#https://css-tricks.com/almanac/properties/g/grid/grid-template-columns/
def send_contract_email():
     
    # Ask for the contract ID
    contract_id = ask_for_id('contract',True)
    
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
        monarch.image,
        witcher.image,
        monster.image,
        contract.contract_complete
    FROM contract
    INNER JOIN monarch ON monarch.id = contract.monarch_id
    INNER JOIN witcher ON witcher.id = contract.witcher_id
    INNER JOIN monster ON monster.id = contract.monster_id
    WHERE contract.id = ?;
    '''
    sql_result = sql_fetch(sql_query, contract_id)

    #check in contract is complete
    if sql_result[0][10] == 0:

      # Image processing
      # Monarch
      base64_utf8_str = base64.b64encode(sql_result[0][7]).decode('utf-8')
      monarch_image = f'data:image/png;base64,{base64_utf8_str}'
      
      # Witcher
      base64_utf8_str = base64.b64encode(sql_result[0][8]).decode('utf-8')
      witcher_image = f'data:image/png;base64,{base64_utf8_str}'

      # Monster
      base64_utf8_str = base64.b64encode(sql_result[0][9]).decode('utf-8')
      monster_image = f'data:image/png;base64,{base64_utf8_str}'

      # Generate the HTML 'header'
      html_header = '''
  <!DOCTYPE html>

  <html>

    <head>
    
      <title>Contract creation</title>

      <style>

      body {
        background-color: #e5ab182c;
      }
        
        p {
          font-family: Georgia, 'Times New Roman', Times, serif;
          font-size: 1.2em;
        }

        h1 {
          font-family: "Old English Text MT", serif;
          font-size: 1.5em;
          font-weight: normal;
        }

        .top-row,
        .bottom-row {
          display: grid;
          grid-template-columns: repeat(5, 1fr);
          justify-items: center;
          align-items: center;
          column-gap: 20px;
          padding-left: 2% ;
          padding-right: 2%;
          background-color: rgb(255, 253, 245);
              }

        .top-row {
          padding-top: 3%;
          border-top: 2px solid black;
          border-left: 2px solid black;
          border-right: 2px solid black;
        }

        .top-row img {
          width: 75%;
          height: auto;
        }

        .bottom-row {
          border-bottom: 2px solid black;
          border-left: 2px solid black;
          border-right: 2px solid black;
        }

        .bottom-row p {
          text-align: center;
        }


      </style>
    
    </head>

    <body>
  '''
      
      # Generate the HTML 'content'
      html_content = f'''

      <h1>Greetings {sql_result[0][1]},</h2>
      <p>We have accepted your Contract (ID:{sql_result[0][0]}) at {sql_result[0][5]} the year {sql_result[0][4]}... </p>


      <div class ="top-row">
          <img src="{monarch_image}" alt="{sql_result[0][1]}">
          <img src="../assets/other/coin.png">
          <img src="{witcher_image}" alt="{sql_result[0][2]}">
          <img src="../assets/other/sword.png">
          <img src="{monster_image}" alt="{sql_result[0][3]}">
      </div>

      <div class="bottom-row">
        <p>{sql_result[0][1]} to pay...</p>
        <p>{sql_result[0][6]} Crowns</p>
        <p>...to {sql_result[0][2]}</p>
        <p>to slay...</p>
        <p>{sql_result[0][3]}</p>
      </div>

      <p>We thank ye,</p>
      <h1>Kaer Morhen</h1>
  '''

      # Generate the HTML 'footer'
      html_footer = '''
    </body>

  </html>
  '''

      # Assemble an HTML file
      html_filename = f'{os.getcwd()}/html/contract-creation{contract_id}.html'

      # Write the HTML file to disk
      with open(html_filename, 'w') as f:
          f.write(html_header)
          f.write(html_content)
          f.write(html_footer)

      # Open the HTML file in a browser
      webbrowser.open(html_filename)
    
    #different email if contract is complete
    else:
      # Image processing
      # Monarch
      base64_utf8_str = base64.b64encode(sql_result[0][7]).decode('utf-8')
      monarch_image = f'data:image/png;base64,{base64_utf8_str}'
      
      # Witcher
      base64_utf8_str = base64.b64encode(sql_result[0][8]).decode('utf-8')
      witcher_image = f'data:image/png;base64,{base64_utf8_str}'

      # Monster
      base64_utf8_str = base64.b64encode(sql_result[0][9]).decode('utf-8')
      monster_image = f'data:image/png;base64,{base64_utf8_str}'

      # Generate the HTML 'header'
      html_header = '''
  <!DOCTYPE html>

  <html>

    <head>
    
      <title>Contract fufilled</title>

      <style>

      body {
        background-color: #e5ab182c;
      }
        
        p {
          font-family: Georgia, 'Times New Roman', Times, serif;
          font-size: 1.2em;
        }

        h1 {
          font-family: "Old English Text MT", serif;
          font-size: 1.5em;
          font-weight: normal;
        }

        .top-row,
        .bottom-row {
          display: grid;
          grid-template-columns: repeat(5, 1fr);
          justify-items: center;
          align-items: center;
          column-gap: 20px;
          padding-left: 2% ;
          padding-right: 2%;
          background-color: rgb(255, 253, 245);
              }

        .top-row {
          padding-top: 3%;
          border-top: 2px solid black;
          border-left: 2px solid black;
          border-right: 2px solid black;
        }

        .top-row img {
          width: 75%;
          height: auto;
        }

        .bottom-row {
          border-bottom: 2px solid black;
          border-left: 2px solid black;
          border-right: 2px solid black;
        }

        .bottom-row p {
          text-align: center;
        }


      </style>
    
    </head>

    <body>
  '''
      
      # Generate the HTML 'content'
      html_content = f'''

      <h1>Greetings {sql_result[0][1]},</h2>
      <p>The Contract (ID:{sql_result[0][0]}) is complete. The monster is slain!  </p>


      <div class ="top-row">
          <img src="{monarch_image}" alt="{sql_result[0][1]}">
          <img src="../assets/other/coin.png">
          <img src="{witcher_image}" alt="{sql_result[0][2]}">
          <img src="../assets/other/sword.png">
          <img src="../assets/other/slain.png" alt="{sql_result[0][3]}">
      </div>

      <div class="bottom-row">
        <p>{sql_result[0][1]} pays...</p>
        <p>{sql_result[0][6]} Crowns</p>
        <p>...to {sql_result[0][2]}</p>
        <p>for slaying... </p>
        <p>{sql_result[0][3]}</p>
      </div>

      <p>We thank ye,</p>
      <h1>Kaer Morhen</h1>
  '''

      # Generate the HTML 'footer'
      html_footer = '''
    </body>

  </html>
  '''

      # Assemble an HTML file
      html_filename = f'{os.getcwd()}/html/contract-fufilled{contract_id}.html'

      # Write the HTML file to disk
      with open(html_filename, 'w') as f:
          f.write(html_header)
          f.write(html_content)
          f.write(html_footer)

      # Open the HTML file in a browser
      webbrowser.open(html_filename)

def send_monster_weekly_email():

  sql_query = '''
  SELECT
      COUNT(monster.id)
  FROM monster
  '''
  sql_result = sql_fetch(sql_query)

  #roll the dice
  monster_id = random.randint(1, sql_result[0][0])
  
  # Execute SQL query
  sql_query = '''
    SELECT
        monster.id, 
        monster.name,
        monster.image,
        monster.type,
        monster.difficulty_level,
        COUNT(contract.id),
        monster.description
    FROM contract
    INNER JOIN monster ON monster.id = contract.monster_id
    WHERE monster.id = ? AND contract.contract_complete = 1
    GROUP BY monster.id
    '''
  sql_result = sql_fetch(sql_query, monster_id)

  # Image processing
  base64_utf8_str = base64.b64encode(sql_result[0][2]).decode('utf-8')
  monster_image = f'data:image/png;base64,{base64_utf8_str}'

   # Generate the HTML 'header'
  html_header = '''
<!DOCTYPE html>

<html>

  <head>
   
    <title>Monster of the week</title>

    <style>

    body {
      background-color: #e5ab182c;
    }
      
      h1 {
        font-family: "Old English Text MT", serif;
        font-size: 6vw;
        font-weight: normal;
        text-align: center;
      }

      h2 {
      font-family: "Old English Text MT", serif;
      font-size: 5vw;
      font-weight: normal;
      margin-bottom: 0.5em;
      text-align: center;
    }
    
      p {
        font-size: 2vw;
      }

      .outer-div  {
        display: flex;
        flex-direction: row;
        justify-content: space-around;
      }

      .inner-div  {
        background-color: rgb(255, 253, 245);
        width: 50%;
        border: 2px solid black;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
      }
      
      .pic-div  {
        width: 45%;

      }

      .pic-div img {
        width: 100%;
        height: auto;
        border: 2px solid black;
      }

      .details-div {
        text-align: center;
        padding-top: 5%;
        
      }

      .desc-div {
        text-align: center;
        width: 60%;
      }

    </style>
   
  </head>

  <body>
  '''
  # Generate the HTML 'content'
  html_content = f'''
    <h1>Monster of the Week</h1>
    <div class="outer-div">
      <div class="pic-div">
        <img src="{monster_image}">
      </div>
      <div class="inner-div">
        <div class="details-div">
          <h2>{sql_result[0][1]}</h2>
          <p>Type: {sql_result[0][3]}</p>
          <p>Difficulty level: {sql_result[0][4]}</p>
          <p>Slain: {sql_result[0][5]}</p>

        </div>
        <div class="desc-div">
          <p>{sql_result[0][6]}</p>
        </div>
      </div>
    </div>
  '''
  # Generate the HTML 'footer'
  html_footer = '''
  </body>

</html>
'''

  # Assemble an HTML file
  html_filename = f'{os.getcwd()}/html/monster-weekly{monster_id}.html'

  # Write the HTML file to disk
  with open(html_filename, 'w') as f:
        f.write(html_header)
        f.write(html_content)
        f.write(html_footer)

  # Open the HTML file in a browser
  webbrowser.open(html_filename)