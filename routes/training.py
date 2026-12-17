from flask import Blueprint, render_template, request, redirect, url_for
from models import Training, BodyPart, Duration
from datetime import datetime

training_bp = Blueprint('training', __name__, url_prefix='/trainings')

BODY_PARTS = ['胸', '背中', '肩', '腕', '脚', '腹', 'ランニング']
HOURS_LIST = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# トレーニング記録一覧
@training_bp.route('/')
def list():
    trainings = Training.select()
    return render_template(
        'training_list.html',
        title='トレーニング記録一覧',
        items=trainings
    )


# トレーニング記録追加
@training_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        body_part_name = request.form['body_part_name']
        hours = int(request.form['hours'])
        training_date = datetime.now()

        body_part, _ = BodyPart.get_or_create(name=body_part_name)
        duration, _ = Duration.get_or_create(hours=hours)

        Training.create(
            body_part=body_part,
            duration=duration,
            training_date=training_date
        )

        return redirect(url_for('training.list'))

    return render_template(
        'training_add.html',
        body_parts=BODY_PARTS,
        hours_list=HOURS_LIST
    )


# トレーニング記録編集
@training_bp.route('/edit/<int:training_id>', methods=['GET', 'POST'])
def edit(training_id):
    training = Training.get_or_none(Training.id == training_id)

    if not training:
        return redirect(url_for('training.list'))

    if request.method == 'POST':
        body_part_name = request.form.get('body_part_name')
        hours = request.form.get('hours', type=int)
        training_date = request.form.get('training_date')

        if body_part_name not in BODY_PARTS or hours not in HOURS_LIST:
            return '入力内容が不正です', 400

        try:
            training_date = datetime.strptime(training_date, '%Y-%m-%d')
        except (ValueError, TypeError):
            return '日付が不正です', 400

        body_part, _ = BodyPart.get_or_create(name=body_part_name)
        duration, _ = Duration.get_or_create(hours=hours)

        training.body_part = body_part
        training.duration = duration
        training.training_date = training_date
        training.save()

        return redirect(url_for('training.list'))

    return render_template(
        'training_edit.html',
        training=training,
        body_parts=BODY_PARTS,
        hours_list=HOURS_LIST
    )

@training_bp.route('/delete/<int:training_id>', methods=['POST'])
def delete(training_id):
    training = Training.get_or_none(Training.id == training_id)

    if training:
        training.delete_instance()

    return redirect(url_for('training.list'))