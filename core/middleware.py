from django.utils import translation

class LanguageMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user_language = request.META.get('HTTP_ACCEPT_LANGUAGE', 'en') # Default to English
        # Or you could get it from a user's profile if they're authenticated
        # if request.user.is_authenticated:
        #     user_language = request.user.language_preference

        translation.activate(user_language)
        request.LANGUAGE_CODE = translation.get_language()

        response = self.get_response(request)
        translation.deactivate()
        return response
