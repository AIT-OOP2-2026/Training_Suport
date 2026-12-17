from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from models import Training, BodyPart, Duration
from datetime import datetime

training_bp = Blueprint('training', __name__, url_prefix='/trainings')


# トレーニング記録一覧
@training_bp.route('/')
def list():
    trainings = Training.select()
    return render_template(
        'training_list.html',
        title='トレーニング記録一覧',
        items=trainings
    )


# カレンダー用データ取得
@training_bp.route('/calendar-events')
def calendar_events():
    trainings = Training.select()

    events = []

    for training in trainings:
        events.append({
            'title': f'{training.body_part.name} {training.duration.hours}時間',
            'start': training.training_date.strftime('%Y-%m-%d'),
            'allDay': True
        })

    return jsonify(events)


# トレーニング記録追加
@training_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        body_part_name = request.form['body_part_name']
        hours = int(request.form['hours'])

        body_part, _ = BodyPart.get_or_create(name=body_part_name)
        duration, _ = Duration.get_or_create(hours=hours)

        Training.create(
            body_part=body_part,
            duration=duration,
            training_date=datetime.now()
        )

        return redirect(url_for('training.list'))

    body_parts = [part.name for part in BodyPart.select()]
    hours_list = range(1, 11)

    return render_template(
        'training_add.html',
        body_parts=body_parts,
        hours_list=hours_list
    )


# トレーニング記録編集
@training_bp.route('/edit/<int:training_id>', methods=['GET', 'POST'])
def edit(training_id):
    training = Training.get_or_none(Training.id == training_id)

    if not training:
        return redirect(url_for('training.list'))

    if request.method == 'POST':
        body_part_name = request.form['body_part_name']
        hours = int(request.form['hours'])

        body_part, _ = BodyPart.get_or_create(name=body_part_name)
        duration, _ = Duration.get_or_create(hours=hours)

        training.body_part = body_part
        training.duration = duration
        training.save()

        return redirect(url_for('training.list'))

    body_parts = [part.name for part in BodyPart.select()]
    hours_list = range(1, 11)

    return render_template(
        'training_edit.html',
        training=training,
        body_parts=body_parts,
        hours_list=hours_list
    )
