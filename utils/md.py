from django.utils.deprecation import MiddlewareMixin
from django.shortcuts import redirect


class DemoMiddleware(MiddlewareMixin):
    def process_request(self, request):
        if request.path_info == '/login/':
            return

        user_info = request.session.get('user_info')
        #1.有值，表示登录，则继续
        if user_info:
            request.unicom_userid = user_info['id']
            request.unicom_username = user_info['username']
            return

        #2.无值=None
        return redirect('/login/')


    def process_response(self, request, response):
        return response