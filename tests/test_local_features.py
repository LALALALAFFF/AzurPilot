"""Regression tests for the local-only build. No emulator or network required."""
import json
from pathlib import Path
from types import SimpleNamespace
import unittest

from module.config.local_features import mask_values, restrict_schema
from module.statistics import cloud_upload
from module.statistics.item_mapping import map_items
from module.notify.notify import handle_notify


ROOT = Path(__file__).resolve().parents[1]


class LocalFeatures(unittest.TestCase):
    def test_legacy_preferences(self):
        data = {'Alas': {'Error': {'AdbOfflineRestart': True, 'OnePushConfig': 'example'},
                         'DropRecord': {'CloudUpload': True, 'TelemetryReport': True,
                                        'CommissionRecord': 'save_and_upload', 'ResearchRecord': 'upload'}}}
        mask_values(data)
        self.assertEqual(data['Alas']['Error'], {'AdbOfflineRestart': True, 'OnePushConfig': ''})
        self.assertEqual(data['Alas']['DropRecord'], {
            'CloudUpload': False, 'TelemetryReport': False,
            'CommissionRecord': 'save_and_upload', 'ResearchRecord': 'do_not'})
        config = SimpleNamespace(DropRecord_CloudUpload=True, DropRecord_ResearchRecord='upload')
        self.assertFalse(cloud_upload.permitted(config, 'research'))
        self.assertIsNone(cloud_upload.resume_pending(config))
        self.assertFalse(handle_notify('provider: custom', title='test'))

    def test_local_controls_and_statistics(self):
        folder = ROOT / 'module/config/argument'
        args = json.loads((folder / 'args.json').read_text(encoding='utf-8'))
        menu = json.loads((folder / 'menu.json').read_text(encoding='utf-8'))
        restrict_schema(args, menu)
        self.assertFalse(any('EmulatorManager' in group.get('tasks', []) for group in menu.values()))
        self.assertFalse(args['Alas']['Error']['AdbOfflineRestart']['value'])
        self.assertFalse(args['Alas']['EmulatorManagement']['ForceScheduledRestart']['value'])
        for name in ('TelemetryReport', 'CloudUpload'):
            self.assertEqual(args['Alas']['DropRecord'][name]['display'], 'hide')
        self.assertEqual(map_items([{'item': 'coin', 'amount': 2}, {'item': 'coin', 'amount': 5}], []),
                         [{'item': 'coin', 'tag': '', 'amount': 7}])


if __name__ == '__main__':
    unittest.main()
