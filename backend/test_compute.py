import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from app import app


class FrontendTests(unittest.TestCase):
    def test_react_assets_and_page_routes(self):
        with TemporaryDirectory() as directory, patch('app.build_dir', Path(directory)):
            root = Path(directory)
            (root / 'index.html').write_text('calculator')
            (root / 'static').mkdir()
            (root / 'static/main.js').write_text('script')
            client = app.test_client()
            for path in ['/', '/calculator', '/static/main.js']:
                with client.get(path) as response:
                    self.assertEqual(response.status_code, 200)
                    self.assertEqual(response.data, b'script' if path.endswith('.js') else b'calculator')
            self.assertEqual(client.get('/static/missing.js').status_code, 404)


class ComputeTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def compute(self, expression, operation):
        return self.client.post('/compute', json={
            'expression': expression,
            'operation': operation,
        })

    def test_partial_preserves_case(self):
        response = self.compute('X^2 + x', 'ParDer X')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['result'], '2*X')
        self.assertEqual(self.compute('X^2 + x', 'parder x').json['result'], '1')

    def test_single_variable_need_not_be_x(self):
        self.assertEqual(self.compute('t^2', 'der').json['result'], '2*t')
        self.assertEqual(self.compute('t', 'int').json['result'], 't**2/2')

    def test_constant_and_multivariable_defaults(self):
        self.assertEqual(self.compute('3', 'int').json['result'], '3*x')
        self.assertEqual(self.compute('x*y', 'der').json['result'], 'y')

    def test_missing_variable(self):
        self.assertEqual(self.compute('x^2', 'parder X').status_code, 400)
