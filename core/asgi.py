"""
ASGI config for core project.

It exposes the ASGI callable as a module-level variable named ``application``.
"""

import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter

django_asgi_app = get_asgi_application()

from faceapp.routing import websocket_urlpatterns
from faceapp.ws_auth import make_middleware_stack

application = ProtocolTypeRouter({
    'http': django_asgi_app,
    'websocket': make_middleware_stack(URLRouter(websocket_urlpatterns)),
})
