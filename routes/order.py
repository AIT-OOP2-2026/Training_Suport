from flask import Blueprint, render_template, request, redirect, url_for
from models import Order, User, Product
from datetime import datetime

# Blueprintの作成
order_bp = Blueprint('order', __name__, url_prefix='/orders')


@order_bp.route('/')
def list():
    orders = Order.select()
    return render_template('order_list.html', title='注文一覧', items=orders)


@order_bp.route('/add', methods=['GET', 'POST'])
def add():
        if request.method == 'POST':
            product_id = request.form.get('product_id', type=int)
        duration = request.form.get('duration', type=int)

        if Product.get_or_none(Product.id == product_id) is None or duration not in range(0,10):
            return '入力内容が正しくありません', 400

        order.product = product_id
        order.duration = duration
        order.save()
        return redirect(url_for('order.list'))
    
        users = User.select()
        products = Product.select()
        return render_template('order_add.html', users=users, products=products)


@order_bp.route('/edit/<int:order_id>', methods=['GET', 'POST'])
@order_bp.route('/edit/<int:order_id>', methods=['GET', 'POST'])
def edit(order_id):
    order = Order.get_or_none(Order.id == order_id)

    if not order:
        return redirect(url_for('order.list'))

    if request.method == 'POST':
        product_id = request.form.get('product_id', type=int)
        duration = request.form.get('duration', type=int)

        if Product.get_or_none(Product.id == product_id) is None or duration not in range(0, 11):
            return '入力内容が正しくありません', 400

        order.product = product_id
        order.duration = duration
        order.save()

        return redirect(url_for('order.list'))

    products = Product.select()

    return render_template(
        'order_edit.html',
        order=order,
        products=products
    )