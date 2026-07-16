from rest_framework.response import Response


def success_response(
    data=None,
    message="Success",
    status_code=200,
):
    """
    Standard success response format.
    """

    return Response(
        {
            "success": True,
            "message": message,
            "data": data,
        },
        status=status_code,
    )


def error_response(
    message="Something went wrong.",
    errors=None,
    status_code=400,
):
    """
    Standard error response format.
    """

    return Response(
        {
            "success": False,
            "message": message,
            "errors": errors,
        },
        status=status_code,
    )