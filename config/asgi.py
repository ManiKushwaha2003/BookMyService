# """
# ASGI config for config project.

# It exposes the ASGI callable as a module-level variable named ``application``.

# For more information on this file, see
# https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/
# """

# import os
# from channels.routing import ProtocolTypeRouter,URLRouter
# import apps.chat.routing


# from django.core.asgi import get_asgi_application

# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')


# application = get_asgi_application()

# application = ProtocolTypeRouter({
#     'http':get_asgi_application(),
#     'websocket':URLRouter(
#         apps.chat.routing.websocket_urlpatterns
#     ),
# })


"""
ASGI config for config project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Pehle Django load karo
django_asgi_app = get_asgi_application()

# Django load hone ke BAAD hi channels aur apps ka import karo
from channels.routing import ProtocolTypeRouter, URLRouter  # noqa: E402
import apps.chat.routing  # noqa: E402

application = ProtocolTypeRouter({
    'http': django_asgi_app,
    'websocket': URLRouter(
        apps.chat.routing.websocket_urlpatterns
    ),
})