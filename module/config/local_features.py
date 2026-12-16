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
                  'Off by default. Allows restarts on disconnect, repeated failure or watchdog timeout. Scheduled restarts are separate.'),
        'ja-JP': ('研究報酬の画像', '委託報酬の画像', 'ローカル集計のみ', '画像を保存して集計',
                  '障害時にエミュレーターを再起動', '初期値はオフ。切断、連続失敗、監視タイムアウト時の再起動を許可します。定期再起動は別設定です。'),
        'zh-TW': ('科研掉落截圖', '委託掉落截圖', '僅在本機統計', '統計並儲存截圖', '故障時自動重啟模擬器',
                  '預設關閉。開啟後允許斷線、連續失敗或監控逾時時重啟模擬器。定時重啟另行設定。'),
    }
    research, commission, local, save, title, help_text = labels.get(language, (
        '科研掉落截图', '委托掉落截图', '仅在本机统计', '统计并保存截图', '故障时自动重启模拟器',
        '默认关闭。开启后允许断连、连续失败或监护超时时重启模拟器。定时重启单独设置。'))
    for name, label in [('ResearchRecord', research), ('CommissionRecord', commission)]:
        field = translations.get('DropRecord', {}).get(name)
        if field is not None:
            field.update(name=label, help=local, upload=local, save_and_upload=save, do_not=local)
    error = translations.get('Error', {}).get('AdbOfflineRestart')
    if error is not None:
        error.update(name=title, help=help_text)
