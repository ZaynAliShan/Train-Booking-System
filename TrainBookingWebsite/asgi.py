# Updated: Create sign up view and form handling
# Updated: Add booking cancellation restrictions
# Updated: Improve booking seat selection
# Updated: Set up project structure and base templates
"""
ASGI config for Home project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/3.2/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Home.settings')

application = get_asgi_application()
