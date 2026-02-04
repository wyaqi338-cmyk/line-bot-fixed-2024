import os, json, hmac, hashlib
from http.server import BaseHTTPRequestHandler

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ['/', '/health']:
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'✅ LINE Bot Ready')
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        if self.path == '/callback':
            content_length = int(self.headers['Content-Length'])
            body = self.rfile.read(content_length)
            
            signature = self.headers.get('X-Line-Signature', '')
            secret = os.environ.get('LINE_SECRET', '').encode()
            
            hash = hmac.new(secret, body, hashlib.sha256).hexdigest()
            
            if signature == hash:
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b'OK')
            else:
                self.send_response(400)
                self.end_headers()
        else:
            self.send_response(404)
            self.end_headers()
    
    def log_message(self, format, *args):
        pass

def app(environ, start_response):
    handler = SimpleHandler(environ, start_response, None)
    handler.handle()
    return [b'']
application = app