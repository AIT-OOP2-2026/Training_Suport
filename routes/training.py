from flask import Blueprint, render_template, request, redirect, url_for
from models import Training, BodyPart, Duration
from datetime import datetime

training_bp = Blueprint('training', __name__, url_prefix='/trainings')


@training_bp.route('/')
def list():
    trainings = Training.select()
    return render_template('training_list.html', title='トレーニング記録一覧', items=trainings)


# ★あなたの担当
@training_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        body_part_id = request.form['body_part_id']
        duration_id = request.form['duration_id']
        training_date = datetime.now()
        Training.create(
            body_part=body_part_id,
            duration=duration_id,
            training_date=training_date
        )
        return redirect(url_for('training.list'))
    
    body_parts = BodyPart.select()
    durations = Duration.select()
    return render_template('training_add.html', body_parts=body_parts, durations=durations)


@training_bp.route('/edit/<int:training_id>', methods=['GET', 'POST'])
def edit(training_id):
    training = Training.get_or_none(Training.id == training_id)
    if not training:
        return redirect(url_for('training.list'))

    if request.method == 'POST':
        training.body_part = request.form['body_part_id']
        training.duration = request.form['duration_id']
        training.save()
        return redirect(url_for('training.list'))

    body_parts = BodyPart.select()
    durations = Duration.select()
    return render_template('training_edit.html', training=training, body_parts=body_parts, durations=durations)