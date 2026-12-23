"""Privacy and security response headers for KindnessKarma."""


class PrivacyHeadersMiddleware:
    """Add privacy-protecting HTTP headers to every response.

    - Permissions-Policy blocks browser/WebView access to geolocation, camera,
      and microphone (KindnessKarma never needs them).
    - Referrer-Policy prevents leaking user URLs/identifiers to third parties.
    - nosniff and cache-control reduce data leakage on shared devices.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        response.setdefault('X-Content-Type-Options', 'nosniff')
        response.setdefault('Referrer-Policy', 'strict-origin-when-cross-origin')
        response.setdefault('X-Frame-Options', 'DENY')
        response.setdefault(
            'Permissions-Policy',
            'geolocation=(), camera=(), microphone=(), payment=(), usb=()',
        )
        if request.user.is_authenticated:
            response.setdefault('Cache-Control', 'private, no-store')
        return response
