"""The runtime and the UI must agree even when an older template is installed."""
import unittest

from module.api.config_service import ConfigService
from module.config.config_updater import ConfigUpdater
from module.runtime.remote_access import remote_access_status, start_remote_access_service


class LocalRuntimeTests(unittest.TestCase):
    def test_event_slots(self):
        service = ConfigService()
        runtime = ConfigUpdater().args
        for language in ('zh-CN', 'zh-TW', 'zh-CN-neko', 'ja-JP', 'en-US'):
            schema = service.schema(language)
            self.assertTrue(schema['translations']['EventSortiePause']['Count']['name'])
            for args in (runtime, schema['args']):
                self.assertEqual({key for key, groups in args.items() if 'EventSortiePause' in groups},
                                 {'Event', 'Event2', 'Event3'})
                for slot in ('Event', 'Event2', 'Event3'):
                    fields = args[slot]['EventSortiePause']
                    self.assertEqual(fields['Count']['value'], 0)
                    self.assertEqual(fields['Minutes']['value'], 30)
                    self.assertEqual(fields['Completed']['display'], 'hide')

    def test_remote_access_stays_disabled(self):
        self.assertFalse(start_remote_access_service())
        self.assertFalse(remote_access_status()['enabled'])
