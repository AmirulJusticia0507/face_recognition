import json
from urllib.parse import parse_qs

from django.contrib.auth.models import AnonymousUser
from django.db import close_old_connections
from channels.db import database_sync_to_async
from rest_framework.authtoken.models import Token


@database_sync_to_async
def get_user_for_token(token_key):
    try:
        return Token.objects.select_related('user').get(key=token_key).user
    except Token.DoesNotExist:
        return AnonymousUser()


class TokenAuthMiddleware:
    """Autentikasi pengguna WebSocket via query string ?token=<key>."""

    def __init__(self, inner):
        self.inner = inner

    async def __call__(self, scope, receive, send):
        close_old_connections()
        query_string = scope.get('query_string', b'').decode('utf-8')
        params = parse_qs(query_string)
        token_key = params.get('token', [None])[0]
        scope = dict(scope)
        scope['user'] = AnonymousUser()
        if token_key:
            scope['user'] = await get_user_for_token(token_key)
        await self.inner(scope, receive, send)


def make_middleware_stack(inner):
    return TokenAuthMiddleware(inner)
