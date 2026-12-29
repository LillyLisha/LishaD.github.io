import json
from threading import Thread
import unittest
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from rillframe_mock import ObservationServer


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.server = ObservationServer(('127.0.0.1', 0))
        self.thread = Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = f'http://127.0.0.1:{self.server.server_port}/v1/observations'

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def request(self, method, payload=None, suffix=''):
        body = json.dumps(payload).encode('utf-8') if payload is not None else None
        req = Request(self.url + suffix, method=method, data=body, headers={'Content-Type': 'application/json'})
        try:
            response = urlopen(req, timeout=3)
        except HTTPError as exc:
            response = exc
        with response:
            return response.code, json.load(response)

    def observation(self, signal='attention', oid='obs_001'):
        return {'observation_id': oid, 'source': 'sandbox', 'signal': signal}

    def test_attention_and_get(self):
        status, record = self.request('POST', self.observation())
        self.assertEqual((status, record['state']), (201, 'review_required'))
        self.assertEqual(self.request('GET', suffix='/obs_001'), (200, record))

    def test_routine(self):
        status, record = self.request('POST', self.observation('routine'))
        self.assertEqual((status, record['state']), (201, 'recorded'))

    def test_duplicate_and_conflict(self):
        _, first = self.request('POST', self.observation())
        self.assertEqual(self.request('POST', self.observation()), (200, first))
        status, error = self.request('POST', self.observation('routine'))
        self.assertEqual((status, error['error']['code']), (409, 'conflict'))
        self.assertEqual(self.request('GET', suffix='/obs_001'), (200, first))

    def test_invalid_input(self):
        status, error = self.request('POST', self.observation('unknown'))
        self.assertEqual((status, error['error']['code']), (400, 'invalid_input'))
        status, _ = self.request('POST', dict(self.observation(), extra=True))
        self.assertEqual(status, 400)
        status, _ = self.request('POST', self.observation(oid='bad'))
        self.assertEqual(status, 400)

    def test_missing(self):
        status, error = self.request('GET', suffix='/obs_missing')
        self.assertEqual((status, error['error']['code']), (404, 'not_found'))

    def test_body_limit(self):
        status, error = self.request('POST', self.observation(oid='x'*5000))
        self.assertEqual((status, error['error']['code']), (413, 'payload_too_large'))

    def test_invalid_json(self):
        req = Request(self.url, method='POST', data=b'{', headers={'Content-Type':'application/json'})
        with self.assertRaises(HTTPError) as context:
            urlopen(req, timeout=3)
        with context.exception as exc:
            self.assertEqual((exc.code,json.load(exc)['error']['code']), (400,'invalid_json'))


if __name__ == '__main__':
    unittest.main()
