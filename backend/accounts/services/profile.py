def get_user_profile(user):
    """
    Return profile information for the authenticated user.
    """

    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "first_name": user.first_name,
        "last_name": user.last_name,
    }