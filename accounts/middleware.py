from django.utils import timezone
from django.conf import settings


class RequestLoggerMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            username = request.user.username
        else:
            username = 'AnonymousUser'

        ip = request.META.get('REMOTE_ADDR', '')
        now = timezone.now().strftime('%Y-%m-%d %H:%M')
        path = request.path
        log_line = f'[{now}] User: {username} IP: {ip} Path: {path}\n'

        log_path = settings.BASE_DIR / 'requests.log'
        with open(log_path, 'a', encoding='utf-8') as log_file:
            log_file.write(log_line)

        response = self.get_response(request)
        return response
