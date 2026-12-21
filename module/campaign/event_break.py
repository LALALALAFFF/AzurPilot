"""Register optional breaks for the three regular event slots at runtime."""

SLOTS = ('Event', 'Event2', 'Event3')


def register_breaks(args):
    for slot in SLOTS:
        if slot not in args:
            continue
        args[slot]['EventSortiePause'] = {
            'Count': dict(type='input', valuetype='int', value=0, validate=[0, 99999]),
            'Minutes': dict(type='input', valuetype='int', value=30, validate=[1, 10080]),
            'Completed': dict(type='stored', display='hide', value=0),
        }
    return args


def break_labels(language):
    group, count, minutes, help_text = {
        'en-US': ('Sortie breaks', 'Sorties per break', 'Break duration (minutes)',
                  'Set to 0 to disable. Each event slot counts separately.'),
        'ja-JP': ('連続出撃の休止', '連続出撃回数', '休止時間（分）', '0 で無効。各海域で個別に集計します。'),
        'zh-TW': ('連續出擊暫停', '連續出擊次數', '暫停時長（分鐘）', '每張活動圖獨立計數，填 0 關閉。'),
    }.get(language, ('连续出击暂停', '连续出击次数', '暂停时长（分钟）', '每张活动图独立计数，填 0 关闭。'))
    return {'_info': dict(name=group, help=''), 'Count': dict(name=count, help=help_text),
            'Minutes': dict(name=minutes, help='1–10080')}
