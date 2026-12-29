"""Legacy Render/cPanel entry point for Hotel Miramar SG.

The canonical live deployment is the Railway service at
https://hotel-miramar-production.up.railway.app/. This superseded copy (kept for
old Render/cPanel bookmarks and blueprints) redirects every request there so
visitors always reach the current sign-in landing page and hotel home page.
"""
import os

CANONICAL_URL = 'https://hotel-miramar-production.up.railway.app'


def application(environ, start_response):
    path = environ.get('PATH_INFO', '') or '/'
    query = environ.get('QUERY_STRING', '')
    target = CANONICAL_URL + path
    if query:
        target += '?' + query
    start_response('302 Found', [
        ('Location', target),
        ('Cache-Control', 'no-store'),
        ('Content-Type', 'text/plain; charset=utf-8'),
    ])
    return [b'Redirecting to ' + target.encode('utf-8')]


if __name__ == '__main__':
    print('Redirecting to ' + CANONICAL_URL)

