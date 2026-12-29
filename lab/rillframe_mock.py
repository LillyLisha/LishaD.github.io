"""Local-only fictional observation API for a portfolio demonstration.
No production or real transaction data. Records are ephemeral.
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import re
from threading import Lock

COLLECTION = '/v1/observations'
ID = re.compile(r'obs_[a-zA-Z0-9_-]{1,40}\Z')
MAX_BODY = 4096


def valid(data):
    return (isinstance(data, dict) and set(data) == {'observation_id', 'source', 'signal'}
            and isinstance(data['observation_id'], str) and ID.fullmatch(data['observation_id']) is not None
            and data['source'] == 'sandbox' and data['signal'] in ('routine', 'attention'))


class ObservationServer(ThreadingHTTPServer):
    def __init__(self, address=('127.0.0.1', 8765)):
        super().__init__(address, Handler)
        self.records = {}
        self.lock = Lock()


class Handler(BaseHTTPRequestHandler):
    def _json(self, status, payload):
        encoded = json.dumps(payload).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def _error(self, status, code, message):
        self._json(status, {'error': {'code': code, 'message': message}})

    def do_POST(self):
        if self.path != COLLECTION:
            return self._error(404, 'not_found', 'Route or record not found.')
        try:
            length = int(self.headers.get('Content-Length', '0'))
        except ValueError:
            return self._error(400, 'invalid_json', 'Body must be JSON.')
        if length > MAX_BODY:
            return self._error(413, 'payload_too_large', 'Body exceeds 4096 bytes.')
        if length < 0:
            return self._error(400, 'invalid_json', 'Body must be JSON.')
        try:
            data = json.loads(self.rfile.read(length))
        except (ValueError, UnicodeError):
            return self._error(400, 'invalid_json', 'Body must be JSON.')
        if not valid(data):
            return self._error(400, 'invalid_input', 'Provide a valid observation_id, source and signal only.')
        record = dict(data, state='review_required' if data['signal'] == 'attention' else 'recorded')
        with self.server.lock:
            previous = self.server.records.get(data['observation_id'])
            if previous is None:
                self.server.records[data['observation_id']] = record
        if previous is not None and previous != record:
            return self._error(409, 'conflict', 'ID belongs to a different observation.')
        self._json(200 if previous is not None else 201, record)

    def do_GET(self):
        if not self.path.startswith(COLLECTION + '/'):
            return self._error(404, 'not_found', 'Route or record not found.')
        oid = self.path[len(COLLECTION) + 1:]
        with self.server.lock:
            record = self.server.records.get(oid)
        if record is None:
            return self._error(404, 'not_found', 'Route or record not found.')
        self._json(200, record)


if __name__ == '__main__':
    with ObservationServer() as server:
        print('Rillframe fictional lab: http://127.0.0.1:8765 (Ctrl+C to stop)', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
