import unittest
import json
from app import app

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_get_shipments(self):
        response = self.app.get('/api/shipments')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 2)

    def test_get_optimal_route(self):
        response = self.app.post(
            '/api/optimal_route',
            data=json.dumps({'origin': 'New York, USA', 'destination': 'London, UK'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('optimal_route', data)

    def test_get_optimal_route_missing_params(self):
        response = self.app.post(
            '/api/optimal_route',
            data=json.dumps({'destination': 'London, UK'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)

    def test_get_inventory(self):
        response = self.app.get('/api/inventory')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
        self.assertGreater(len(data), 0)

    def test_get_incoterms(self):
        response = self.app.get('/api/incoterms')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
        self.assertGreater(len(data), 0)

    def test_predictive_analytics(self):
        response = self.app.post(
            '/api/predictive_analytics',
            data=json.dumps({'shipment_id': 'SH12345'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('prediction', data)

    def test_demand_forecast(self):
        response = self.app.post(
            '/api/demand_forecast',
            data=json.dumps({'region': 'North America'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('forecast', data)

    def test_data_insights(self):
        response = self.app.get('/api/data_insights')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('total_shipments_processed', data)

class TestWeb(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_index_page(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Welcome to the Global Logistics and Transport Software!', response.data)

    def test_shipments_page(self):
        response = self.app.get('/shipments')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Current Shipments', response.data)

    def test_tools_page(self):
        response = self.app.get('/tools')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Logistics Tools', response.data)

    def test_companies_page(self):
        response = self.app.get('/companies')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Global Transport Companies', response.data)

    def test_supply_chain_page(self):
        response = self.app.get('/supply_chain')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Supply Chain Management', response.data)

    def test_data_engineering_page(self):
        response = self.app.get('/data_engineering')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Data Engineering & Analytics', response.data)

    def test_incoterms_page(self):
        response = self.app.get('/incoterms')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Incoterms 2020 Reference', response.data)

    def test_ai_services_page(self):
        response = self.app.get('/ai_services')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'AI-Powered Logistics', response.data)

    def test_master_tools_page(self):
        response = self.app.get('/master_tools')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Master CS, Affairs & Industrial Tools', response.data)

if __name__ == '__main__':
    unittest.main()
