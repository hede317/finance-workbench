#!/usr/bin/env python3
"""财务部长工作台 静态服务（eyou 工具带 8013）
- /        → index.html（单文件应用）
- /health  → eyou 探活端点 {"ok":true,...}
- 其余     → 目录内静态文件（manifest.json / icon.svg）
"""
import json
import mimetypes
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8013

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype):
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-cache')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split('?')[0].split('#')[0]
        if path in ('/health', '/api/ping'):
            body = json.dumps({'ok': True, 'app': 'finance-workbench', 'port': PORT}).encode()
            self._send(200, body, 'application/json; charset=utf-8')
            return
        if path in ('/', '/index.html'):
            with open(os.path.join(ROOT, 'index.html'), 'rb') as f:
                self._send(200, f.read(), 'text/html; charset=utf-8')
            return
        # 目录内静态文件（防穿越）
        target = os.path.realpath(os.path.join(ROOT, path.lstrip('/')))
        if target.startswith(ROOT + os.sep) and os.path.isfile(target):
            ctype = mimetypes.guess_type(target)[0] or 'application/octet-stream'
            with open(target, 'rb') as f:
                self._send(200, f.read(), ctype)
            return
        self._send(404, b'not found', 'text/plain')

    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0', PORT), Handler).serve_forever()
