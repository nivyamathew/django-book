from rest_framework.throttling import AnonRateThrottle

class BurstRateThrottle(AnonRateThrottle):
    scope = 'burst'
  
class CreateOnlyThrottle(AnonRateThrottle):
    "Limits POST requests to 3 per hour  for anonymous users."
    scope = "create"

    def allow_request(self, request, view):
        # Only throttle POST requests
        if request.method != 'POST':
            return True
        return super().allow_request(request, view)
        