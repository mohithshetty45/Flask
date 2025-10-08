import app


def test_menu_route():
    app.app.testing = True
    client = app.app.test_client()
    r = client.get('/menu')
    assert r.status_code == 200
    assert b'Margherita' in r.data


def test_add_to_cart_and_cart_view():
    app.app.testing = True
    client = app.app.test_client()
    # add one Margherita
    r = client.post('/add_to_cart', data={'item_id': '1', 'quantity': '2'}, follow_redirects=True)
    assert r.status_code == 200
    r = client.get('/cart')
    assert r.status_code == 200
    assert b'Margherita' in r.data
