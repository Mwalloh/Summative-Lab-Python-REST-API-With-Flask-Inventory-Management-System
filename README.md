# INVENTORY MANAGEMENT SYSTEM

## DESCRIPTION

This is a system that allows employees to add, view and delete inventory items.

It fetches real-time product data from from an external API: **OpenFoodFacts API** when a user adds a product by its barcode.

## HOW TO USE

1. Fork the repository
2. Clone the repository:

```bash
    git clone git@github.com:Mwalloh/Summative-Lab-Python-REST-API-With-Flask-Inventory-Management-System.git
```

3. Install dependencies:

```bash
    pipenv install
```

4. Activate the virtual environment:

```bash
    pipenv shell
```

5. Run the program:

```bash
    python3 app.py
```

6. Open the localhost provided in the browser and interact with the system

## Tech Stack
1. **HTML**

2. **Python - Flask**

## API Endpoints

* **GET /inventory** - Get all the available products.

* **GET /inventory/item** - Get a single product.

* **POST /inventory/add** - Add a product.

* **DELETE /inventory/remove** - Remove a product.

## AUTHOR

**Jim Mwalloh** - _Software Engineering_ Student.

## LICENSE 

This project is protected under the **MIT License**.