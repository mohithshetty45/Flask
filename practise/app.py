from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = 'dev-secret-change-me'

MENU = [
    {'id': 1, 'name': 'Margherita Pizza', 'price': 8.50, 'desc': 'Tomato, mozzarella, basil', 'image': 'images/margherita.svg'},
    {'id': 2, 'name': 'Pepperoni Pizza', 'price': 9.50, 'desc': 'Pepperoni, cheese', 'image': 'images/pepperoni.svg'},
    {'id': 3, 'name': 'Veggie Burger', 'price': 7.00, 'desc': 'Grilled patty, salad', 'image': 'images/burger.svg'},
    {'id': 4, 'name': 'Caesar Salad', 'price': 5.50, 'desc': 'Romaine, croutons, dressing', 'image': 'images/salad.svg'},
]


def get_cart():
    return session.get('cart', {})


def save_cart(cart):
    session['cart'] = cart


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/menu')
def menu():
    return render_template('menu.html', menu=MENU)


@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    try:
        item_id = int(request.form.get('item_id'))
        qty = int(request.form.get('quantity', 1))
    except (TypeError, ValueError):
        flash('Invalid input')
        return redirect(url_for('menu'))

    cart = get_cart()
    key = str(item_id)
    cart_item = cart.get(key, {'qty': 0})
    cart_item['qty'] = cart_item.get('qty', 0) + qty
    cart_item['id'] = item_id
    cart[key] = cart_item
    save_cart(cart)
    flash('Added to cart.')
    return redirect(url_for('menu'))


@app.route('/cart')
def cart_view():
    cart = get_cart()
    items = []
    total = 0.0
    for key, val in cart.items():
        item = next((m for m in MENU if m['id'] == val['id']), None)
        if not item:
            continue
        subtotal = item['price'] * val['qty']
        items.append({'id': item['id'], 'name': item['name'], 'price': item['price'], 'qty': val['qty'], 'subtotal': subtotal})
        total += subtotal
    return render_template('cart.html', items=items, total=total)


@app.route('/update_cart', methods=['POST'])
def update_cart():
    cart = get_cart()
    for key in list(cart.keys()):
        try:
            qty = int(request.form.get(f'qty_{key}', 0))
        except (TypeError, ValueError):
            qty = 0
        if qty <= 0:
            cart.pop(key, None)
        else:
            cart[key]['qty'] = qty
    save_cart(cart)
    flash('Cart updated.')
    return redirect(url_for('cart_view'))


@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        name = request.form.get('name', 'Guest')
        address = request.form.get('address', '')
        cart = get_cart()
        if not cart:
            flash('Your cart is empty')
            return redirect(url_for('menu'))
        items = []
        total = 0.0
        for key, val in cart.items():
            item = next((m for m in MENU if m['id'] == val['id']), None)
            if not item:
                continue
            subtotal = item['price'] * val['qty']
            items.append({'name': item['name'], 'qty': val['qty'], 'subtotal': subtotal})
            total += subtotal
        # In real app we'd persist the order here
        session.pop('cart', None)
        return render_template('order_success.html', name=name, address=address, items=items, total=total)
    else:
        return render_template('checkout.html')


if __name__ == '__main__':
    app.run(debug=True)
