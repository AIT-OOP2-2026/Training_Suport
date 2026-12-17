from datetime import date, datetime, time, timedelta
from flask import Flask, render_template, request
from peewee import fn
from models import initialize_database, BodyPart, Duration, Training
from routes import blueprints

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)

WEEKDAYS = ['月', '火', '水', '木', '金', '土', '日']
BODY_PART_COLORS = {
    '胸': '#007aff',
    '背中': '#5856d6',
    '肩': '#af52de',
    '腕': '#ff9500',
    '脚': '#34c759',
    '腹': '#ff2d55',
    'ランニング': '#5ac8fa',
}

# ホームページのルート
@app.route('/')
def index():
    period = request.args.get('period', 'day')
    if period not in ('day', 'week'):
        period = 'day'

    today = date.today()
    date_param = request.args.get('date')
    try:
        target_date = date.fromisoformat(date_param) if date_param else today
    except ValueError:
        target_date = today

    if period == 'week':
        start_date = target_date - timedelta(days=target_date.weekday())
        end_date = start_date + timedelta(days=6)
        start_dt = datetime.combine(start_date, time.min)
        end_dt = datetime.combine(start_date + timedelta(days=7), time.min)
        end_text = (
            f'{end_date.year}/{end_date.month}/{end_date.day}'
            if end_date.year != start_date.year
            else f'{end_date.month}/{end_date.day}'
        )
        period_label = (
            f'{start_date.year}/{start_date.month}/{start_date.day}'
            f'({WEEKDAYS[start_date.weekday()]}) 〜 '
            f'{end_text}({WEEKDAYS[end_date.weekday()]})'
        )
        prev_date = (start_date - timedelta(days=7)).isoformat()
        next_date = (start_date + timedelta(days=7)).isoformat()
        is_current = start_date == (today - timedelta(days=today.weekday()))
    else:
        start_date = target_date
        start_dt = datetime.combine(target_date, time.min)
        end_dt = start_dt + timedelta(days=1)
        period_label = (
            f'{target_date.year}/{target_date.month}/{target_date.day}'
            f'({WEEKDAYS[target_date.weekday()]})'
        )
        prev_date = (target_date - timedelta(days=1)).isoformat()
        next_date = (target_date + timedelta(days=1)).isoformat()
        is_current = target_date == today

    # 部位ごとの合計時間を集計し、多い順（同じなら部位名順）で取得
    total_hours_expr = fn.SUM(Duration.hours).alias('total_hours')
    rows = (
        Training
        .select(
            BodyPart.name.alias('name'),
            total_hours_expr,
        )
        .join(BodyPart, on=(Training.body_part == BodyPart.id))
        .switch(Training)
        .join(Duration, on=(Training.duration == Duration.id))
        .where(
            (Training.training_date >= start_dt)
            & (Training.training_date < end_dt)
        )
        .group_by(BodyPart.id, BodyPart.name)
        .order_by(fn.SUM(Duration.hours).desc(), BodyPart.name.asc())
        .dicts()
    )

    rows_list = list(rows)
    total_hours = sum(row['total_hours'] or 0 for row in rows_list)
    max_hours = max((row['total_hours'] or 0 for row in rows_list), default=0)

    part_stats = []
    for row in rows_list:
        hours = row['total_hours'] or 0
        part_stats.append({
            'name': row['name'],
            'hours': hours,
            'width_pct': round((hours / max_hours) * 100, 1) if max_hours > 0 else 0,
            'color': BODY_PART_COLORS.get(row['name'], '#007aff'),
        })

    # 1週間表示のときだけ、月〜日の日別合計縦棒グラフ用データを作成
    daily_bars = []
    if period == 'week':
        daily_totals = [0] * 7
        week_records = (
            Training
            .select(
                Training.training_date.alias('training_date'),
                Duration.hours.alias('hours'),
            )
            .join(Duration, on=(Training.duration == Duration.id))
            .where(
                (Training.training_date >= start_dt)
                & (Training.training_date < end_dt)
            )
            .dicts()
        )
        for record in week_records:
            raw_date = record['training_date']
            if raw_date is None:
                continue
            if isinstance(raw_date, datetime):
                rec_date = raw_date.date()
            elif isinstance(raw_date, str):
                rec_date = date.fromisoformat(raw_date[:10])
            else:
                rec_date = raw_date
            day_index = (rec_date - start_date).days
            if 0 <= day_index < 7:
                daily_totals[day_index] += record['hours'] or 0

        daily_max = max(daily_totals, default=0)
        for i in range(7):
            d = start_date + timedelta(days=i)
            h = daily_totals[i]
            daily_bars.append({
                'label': WEEKDAYS[i],
                'date_str': d.isoformat(),
                'hours': h,
                'height_pct': round((h / daily_max) * 100, 1) if daily_max > 0 else 0,
                'is_today': d == today,
            })

    return render_template(
        'index.html',
        period=period,
        selected_date_str=target_date.isoformat(),
        period_label=period_label,
        prev_date=prev_date,
        next_date=next_date,
        is_current=is_current,
        total_hours=total_hours,
        part_stats=part_stats,
        daily_bars=daily_bars,
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)