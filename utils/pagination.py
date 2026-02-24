from django.utils.safestring import mark_safe


class Pagination:
    """
    Reusable paginator that:
    - reads current page from request.GET
    - slices a queryset
    - generates Bootstrap-compatible pager HTML

    前端:
        <ul class="pagination">{{ pager_string }}</ul>
    """

    def __init__(self, request, queryset, page_param="page", page_size=10, plus=5):
        self.request = request
        self.queryset = queryset
        self.page_param = page_param
        self.page_size = int(page_size)
        self.plus = int(plus)

        self.page = self._get_page()
        self.total_count = self._get_total_count()
        self.total_page = self._get_total_page()
        self.page = self._clamp_page(self.page)

    def _get_page(self):
        try:
            page = int(self.request.GET.get(self.page_param, 1))
        except (TypeError, ValueError):
            page = 1
        if page < 1:
            page = 1
        return page

    def _get_total_count(self):
        # QuerySet has count(); fallback to len() for plain sequences.
        if hasattr(self.queryset, "count"):
            return self.queryset.count()
        return len(self.queryset)

    def _get_total_page(self):
        if self.page_size <= 0:
            return 1
        total_page, remainder = divmod(self.total_count, self.page_size)
        if remainder:
            total_page += 1
        if total_page <= 0:
            total_page = 1
        return total_page

    def _clamp_page(self, page):
        if page > self.total_page:
            return self.total_page
        return page

    @property
    def page_queryset(self):
        start = (self.page - 1) * self.page_size
        end = self.page * self.page_size
        return self.queryset[start:end]

    def _url_with_page(self, page_value):
        # Preserve existing query params (e.g. search filters) and only change page.
        params = self.request.GET.copy()
        params[self.page_param] = page_value
        return "?" + params.urlencode()

    @property
    def pager_string(self):
        start_page = self.page - self.plus
        if start_page < 1:
            start_page = 1
        end_page = self.page + self.plus
        if end_page > self.total_page:
            end_page = self.total_page

        pager_list = []

        # Previous
        if self.page <= 1:
            pager_list.append(
                '<li class="page-item disabled"><a class="page-link" href="{0}">上一页</a></li>'.format(
                    self._url_with_page(1)
                )
            )
        else:
            pager_list.append(
                '<li class="page-item"><a class="page-link" href="{0}">上一页</a></li>'.format(
                    self._url_with_page(self.page - 1)
                )
            )

        # Pages window
        for i in range(start_page, end_page + 1):
            if i == self.page:
                element = '<li class="page-item active"><a class="page-link" href="{0}">{1}</a></li>'.format(
                    self._url_with_page(i), i
                )
            else:
                element = '<li class="page-item"><a class="page-link" href="{0}">{1}</a></li>'.format(
                    self._url_with_page(i), i
                )
            pager_list.append(element)

        # Next
        if self.page >= self.total_page:
            pager_list.append(
                '<li class="page-item disabled"><a class="page-link" href="{0}">下一页</a></li>'.format(
                    self._url_with_page(self.total_page)
                )
            )
        else:
            pager_list.append(
                '<li class="page-item"><a class="page-link" href="{0}">下一页</a></li>'.format(
                    self._url_with_page(self.page + 1)
                )
            )

        return mark_safe("".join(pager_list))

