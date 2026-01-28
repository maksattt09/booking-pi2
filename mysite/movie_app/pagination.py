from rest_framework.pagination import PageNumberPagination


class CategoryListAPIViewPagination(PageNumberPagination):
    page_size = 2

class MovieListAPIViewPagination(PageNumberPagination):
    page_size = 2

class GenreListAPIViewPagination(PageNumberPagination):
    page_size = 2