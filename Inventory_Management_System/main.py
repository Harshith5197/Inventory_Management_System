import io
import base64
import matplotlib.pyplot as plt
from flask import Flask, render_template, request, redirect, url_for
from inventory import (
    add_product,
    update_product,
    delete_product,
    view_products,
    sell_product as inventory_sell_product
)

app = Flask(__name__)

# ---------------------------
# Home: View All Products
# ---------------------------
@app.route('/')
def home():
    products = view_products()
    return render_template('index.html', products=products)

# ---------------------------
# Add Product
# ---------------------------
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        category = request.form['category']
        quantity = int(request.form['quantity'])
        price = float(request.form['price'])
        reorder = int(request.form['reorder_level'])
        add_product(name, category, quantity, price, reorder)
        return redirect(url_for('home'))
    return render_template('add_product.html')

# ---------------------------
# Update Product
# ---------------------------
@app.route('/update/<int:product_id>', methods=['GET', 'POST'])
def update(product_id):
    if request.method == 'POST':
        quantity = request.form.get('quantity')
        price = request.form.get('price')
        update_product(product_id, int(quantity) if quantity else None,
                       float(price) if price else None)
        return redirect(url_for('home'))
    return render_template('update_product.html', product_id=product_id)

# ---------------------------
# Delete Product
# ---------------------------
@app.route('/delete/<int:product_id>')
def delete(product_id):
    delete_product(product_id)
    return redirect(url_for('home'))

# ---------------------------
# Low Stock Alerts
# ---------------------------
@app.route('/low_stock')
def low_stock():
    low_products = [p for p in view_products() if p[3] < p[5]]
    return render_template('low_stock.html', products=low_products)

# ---------------------------
# Sell Product
# ---------------------------
@app.route('/sell/<int:product_id>', methods=['GET', 'POST'])
def sell_product(product_id):
    if request.method == 'POST':
        sold_qty = int(request.form['quantity'])
        inventory_sell_product(product_id, sold_qty)
        return redirect(url_for('home'))
    return render_template("sell_product.html", product_id=product_id)

# ---------------------------
# Charts: Stock Levels
# ---------------------------
@app.route('/charts')
def charts():
    products = view_products()

    # Extract product names & quantities
    names = [p[1] for p in products]   # Assuming index 1 = product name
    quantities = [p[3] for p in products]  # Assuming index 3 = quantity

    # Create Matplotlib figure
    plt.figure(figsize=(8, 5))
    plt.bar(names, quantities, color='skyblue')
    plt.title("Product Stock Levels")
    plt.xlabel("Products")
    plt.ylabel("Quantity Available")
    plt.xticks(rotation=30)
    plt.tight_layout()

    # Save plot to a BytesIO buffer
    img = io.BytesIO()
    plt.savefig(img, format='png')
    img.seek(0)
    chart_url = base64.b64encode(img.getvalue()).decode()
    plt.close()

    return render_template("charts.html", chart_url=chart_url)

# ---------------------------
# Run App
# ---------------------------
if __name__ == '__main__':
    app.run(debug=True)
