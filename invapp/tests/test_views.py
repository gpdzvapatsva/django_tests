from django.test import TestCase, SimpleTestCase

class TestIndex(TestCase):

    def test_index_status(self):
        response=self.client.get('/')
        self.assertEqual(response.status_code, 200)