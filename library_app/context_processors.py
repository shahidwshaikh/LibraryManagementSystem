from .models import UserProfile


def user_profile(request):
    """Context processor to ensure user profile is available in all templates"""
    context = {}
    if request.user.is_authenticated:
        profile, created = UserProfile.objects.get_or_create(
            user=request.user,
            defaults={'role': 'member'}
        )
        context['user_profile'] = profile
    return context

