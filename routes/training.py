from flask import Blueprint, render_template, request, redirect, url_for
from models import Training, BodyPart, Duration
from datetime import datetime

training_bp = Blueprint('training', __name__, url_prefix='/trainings')

BODY_PARTS = ['胸', '背中', '肩', '腕', '脚', '腹', 'ランニング']
HOURS_LIST = [1, 2, 3, 4, 5, 6, 7, 8]

@training_bp.route('/')
def list():
    trainings = Training.select()
    return render_template('training_list.html', title='トレーニング記録一覧', items=trainings)

@training_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        body_part_name = request.form['body_part_name']
        hours = int(request.form['hours'])
        training_date = datetime.now()

        # 未登録なら自動で作成、登録済みなら既存のデータを取得
        body_part, _ = BodyPart.get_or_create(name=body_part_name)
        duration, _ = Duration.get_or_create(hours=hours)

        Training.create(
            body_part=body_part,
            duration=duration,
            training_date=training_date
        )
        return redirect(url_for('training.list'))
    
    return render_template('training_add.html', body_parts=BODY_PARTS, hours_list=HOURS_LIST)