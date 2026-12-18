import unittest

import export


class ExportTests(unittest.TestCase):
    def test_safe_conversation_id_is_stable_and_safe(self):
        first = export.safe_conversation_id('../../chat:one')
        second = export.safe_conversation_id('../../chat:one')
        self.assertEqual(first, second)
        self.assertNotIn('/', first)
        self.assertNotIn(':', first)

    def test_extract_content_text_list(self):
        item = {
            'data': {
                'content': [
                    {'type': 'text', 'text': 'Hello'},
                    {'type': 'text', 'text': 'world'},
                ]
            }
        }
        self.assertEqual(export.extract_content(item), 'Hello\nworld')

    def test_get_role(self):
        self.assertEqual(
            export.get_role({'item_type': 'reply', 'data': {'content': 'Hi'}}),
            'ai',
        )
        self.assertEqual(
            export.get_role({'item_type': 'question', 'data': {'content': 'Hi'}}),
            'user',
        )


if __name__ == '__main__':
    unittest.main()
