from rest_framework.pagination import PageNumberPagination


class OptionalPageNumberPagination(PageNumberPagination):
    """
    Pagination that is compatible with existing clients.

    - Without the ``page`` or ``page_size`` parameter: returns the same
    simple list as before.
    - With ``?page=2`` or ``?page_size=10``: returns a paginated response
    (count / next / previous / results).

    To enable pagination by default, set ``paginate_by_default = True``.
    (In this case, tests that expect a simple list must be updated to use
    ``response.data["results"]`` instead.)
    """

    page_size = 20
    page_size_query_param = "page_size"
    max_page_size = 100
    paginate_by_default = False

    def paginate_queryset(self, queryset, request, view=None):
        wants_page = (
            self.page_query_param in request.query_params
            or self.page_size_query_param in request.query_params
        )

        if not (self.paginate_by_default or wants_page):
            return None

        if hasattr(queryset, "ordered") and not queryset.ordered:
            queryset = queryset.order_by("pk")

        return super().paginate_queryset(queryset, request, view)
