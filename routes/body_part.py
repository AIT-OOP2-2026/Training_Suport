from flask import Blueprint, render_template, request, redirect, url_for
from models import BodyPart

body_part_bp = Blueprint('body_part', __name__, url_prefix='/body_parts')


@body_part_bp.route('/')
def list():
    body_parts = BodyPart.select()
    return render_template('body_part_list.html', title='部位一覧', items=body_parts)


# ★あなたの担当
@body_part_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        BodyPart.create(name=name)
        return redirect(url_for('body_part.list'))
    
    return render_template('body_part_add.html')


@body_part_bp.route('/edit/<int:body_part_id>', methods=['GET', 'POST'])
def edit(body_part_id):
    body_part = BodyPart.get_or_none(BodyPart.id == body_part_id)
    if not body_part:
        return redirect(url_for('body_part.list'))

    if request.method == 'POST':
        body_part.name = request.form['name']
        body_part.save()
        return redirect(url_for('body_part.list'))

    return render_template('body_part_edit.html', body_part=body_part)