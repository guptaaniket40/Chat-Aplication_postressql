"""
ASGI config for core project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os

# ✅ STEP 1: sabse pehle settings load karo
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

# ✅ STEP 2: django setup karo (VERY IMPORTANT)
import django
django.setup()

# ✅ STEP 3: ab baaki imports
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from chat.routing import websocket_urlpatterns

# ✅ STEP 4: application define
application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": URLRouter(websocket_urlpatterns),
})