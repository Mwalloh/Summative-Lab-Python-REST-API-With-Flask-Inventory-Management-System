from flask import Flask, request, render_template,jsonify, redirect, url_for
import requests
from data.data import products

app = Flask(__name__)

def get_data(barcode):
    
    url = f"https://world.openfoodfacts.net/api/v2/product/{barcode}"
    response = requests.get(url)
    
    if response.status_code != 200:
        return []
    
    data = response.json()
    return data 

@app.route('/')
def home():
    return render_template('index.html')

""" User gets all items in the inventory """
@app.route('/inventory', methods=['GET'])
def get_items():
    id = request.args.get('id')
    code = request.args.get('code')
    
    the_product = None
    if id:
        for p in products:
            if p['code'] == id:
                the_product=p
                
    if code:
        for p in products:
            if code == p['code']:
                products.remove(p)
                
             
    return render_template('products.html', products=products,product=the_product)

""" User gets an item by its id """
@app.route('/inventory/item',methods=["POST"])
def post_item_field():
    id = request.form.get("id")
    
    if id not in [p['code'] for p in products]:
        return """
        <h1>PRODUCT DOES NOT EXIST!</h1>
        <p>To be able to view it, add it in the <b>"Add Product"</b> section.</p>
        """
    
    return  redirect(url_for("get_items",id=id))
    
""" 
-> User adds an item to the inventory 
    1. User enters a product's barcode
    2. Data about the product is fetched from the API
    3. Product data is added to the inventory
"""
@app.route('/inventory/add', methods=['POST'])
def add_item():
    req = request.form.get('code')
    data = get_data(req)
    
    if data['code'] in [p['code'] for p in products]:
        return "<h1>PRODUCT ALREADY EXISTS!</h1>", 200
        
    products.append(data)
    return redirect(url_for('get_items'))
    
""" 
-> User enters the id(barcode) of the item to be updated
    1. Data about the product is fetched
    2. User chooses what they would like to change
    3. Changes are applied and saved
"""
@app.route('/inventory/update', methods=['PATCH'])
def update_item():
    ...
    
"""
-> User deletes an item by its id(barcode)
    1. User enters the barcode of the item to be deleted
    2. The item is deleted and removed from the inventory
"""

@app.route('/inventory/remove', methods=['DELETE'])
def remove_item():
    code = request.get_json()
                
    return redirect(url_for('get_items', code=code))
    


if __name__ == "__main__":
    app.run(port=5555, debug=True)