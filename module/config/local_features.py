"""Local-only restrictions applied after legacy configuration and task overrides."""
DISABLED = {
    'DropRecord_CloudUpload': False, 'DropRecord_TelemetryReport': False,
    'Error_OnePushConfig': '', 'Error_LowPushMode': False,
    'Error_LlmAnalysis': False, 'Error_LlmApiKey': '', 'Error_LlmApiBase': '', 'Error_LlmModel': '',
    'DailySummary_Enable': False, 'Scheduler_PushNotification': False,
    'Secretary_OnePushConfig': '', 'OpsiGeneral_IndependentPush': False,
    'OpsiGeneral_OpsiOnePushConfig': '', 'OpsiGeneral_NotifyOpsiMail': False,
}
for group in ('EmulatorInfo', 'EmulatorManager'):
    DISABLED[group + '_EnableRemoteSSH'] = False
    for name in ('RemoteSSHHost', 'RemoteSSHUser', 'RemoteSSHPublicKey', 'RemoteStartCommand', 'RemoteStopCommand'):
        DISABLED[group + '_' + name] = ''


def restrict_schema(args, menu):
    for section in menu.values():
        if isinstance(section, dict) and 'EmulatorManager' in section.get('tasks', []):
            section['tasks'].remove('EmulatorManager')
    for groups in args.values():
        for group, fields in groups.items():
            for name, field in fields.items():
                key = group + '_' + name
                if key in DISABLED:
                    field.update(value=DISABLED[key], display='hide')
                if key in ('DropRecord_ResearchRecord', 'DropRecord_CommissionRecord'):
                    field.update(value='do_not', option=['do_not', 'save_and_upload'])
                if group == 'DailySummary' or name == 'RemoteSSHPort':
                    field['display'] = 'hide'
                if key == 'EmulatorInfo_Emulator' and 'option' in field:
                    field['option'] = [v for v in field['option'] if v != 'SSH']


def mask_values(data):
    for groups in data.values():
        if not isinstance(groups, dict):
            continue
        for group, fields in groups.items():
            if isinstance(fields, dict):
                for name in fields:
                    key = group + '_' + name
                    if key in DISABLED:
                        fields[name] = DISABLED[key]
                    elif key in ('DropRecord_ResearchRecord', 'DropRecord_CommissionRecord') and fields[name] == 'upload':
                        fields[name] = 'do_not'


def local_labels(translations, language='zh-CN'):
    # Keep historical option IDs so that old screenshot choices remain valid.
    labels = {
        'en-US': ('Research screenshots', 'Commission screenshots', 'Local statistics only',
                  'Save screenshots and local statistics', 'Restart emulator on failure',
                  'Requires the Restart task. Disabling Restart blocks both automatic recovery and scheduled restarts.'),
        'ja-JP': ('研究報酬の画像', '委託報酬の画像', 'ローカル集計のみ', '画像を保存して集計',
                  '障害時にエミュレーターを再起動', '再起動タスクが必要です。無効にすると障害復旧と定期再起動も停止します。'),
        'zh-TW': ('科研掉落截圖', '委託掉落截圖', '僅在本機統計', '統計並儲存截圖', '故障時自動重啟模擬器',
                  '需啟用「重啟」任務。關閉該任務會阻止故障恢復和定時重啟。'),
    }
    research, commission, local, save, title, help_text = labels.get(language, (
        '科研掉落截图', '委托掉落截图', '仅在本机统计', '统计并保存截图', '故障时自动重启模拟器',
        '仅在「重启」任务开启时生效。关闭「重启」任务将阻止故障恢复和定时重启游戏或模拟器。'))
    for name, label in [('ResearchRecord', research), ('CommissionRecord', commission)]:
        field = translations.get('DropRecord', {}).get(name)
        if field is not None:
            field.update(name=label, help=local, upload=local, save_and_upload=save, do_not=local)
    restart = translations.get('Task', {}).get('Restart')
    if restart is not None and language in ('zh-CN', 'zh-CN-neko'):
        restart['help'] = '自动重启总开关。关闭后，即使故障恢复或定时重启单独开启，也不会自动重启游戏或模拟器。游戏退出时脚本会停止，等待手动处理。'
    error = translations.get('Error', {}).get('AdbOfflineRestart')
    if error is not None:
        error.update(name=title, help=help_text)
