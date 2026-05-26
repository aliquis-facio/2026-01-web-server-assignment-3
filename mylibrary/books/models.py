from __future__ import annotations
from django.db import models
from django.db.models import QuerySet


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.title} by {self.author}"

    # [1-1] 전체 책 목록 반환
    @classmethod
    def get_all_books(cls) -> QuerySet['Book']:
        # ▼ TODO 1-1-① (1점): 위 함수 시그니처에 리턴 타입 힌트를 추가하세요.
        """
        전체 책 목록 반환
        """
        # ▼ TODO 1-1-② (2점): 모든 Book 객체를 반환하세요.
        return cls.objects.all()

    # [1-2] 특정 저자의 책만 반환 (대소문자 구분 없는 정확 일치)
    @classmethod
    def get_books_by_author(cls, author_name) -> QuerySet['Book']:
        # ▲ TODO 1-2-① (1점): 위 시그니처의 _____ 자리에 매개변수 이름을 작성하세요.
        """
        특정 저자의 책만 반환 (대소문자 구분 없이 정확 일치)
        """
        # ▼ TODO 1-2-② (2점): author 필드를 대소문자 구분 없이 정확 일치로 필터링하세요.
        #     참고:   __iexact 는 'i' + 'exact' = 대소문자 무시(insensitive) + 정확 일치
        return cls.objects.filter(author__iexact = author_name)

    # [1-3] 제목에 키워드가 포함된 책 반환 (대소문자 구분 없는 부분 일치)
    @classmethod
    def get_books_by_title_keyword(cls, keyword) -> QuerySet['Book']:
        # ▲ TODO 1-3-① (1점): 위 시그니처의 _____ 자리에 매개변수 이름을 작성하세요.
        """
        제목에 키워드가 포함된 책 반환 (대소문자 구분 없이)
        """
        # ▼ TODO 1-3-② (2점): title 필드에 키워드가 포함되는지 대소문자 구분 없이 필터링.
        #     참고:   __icontains 는 'i' + 'contains' = 대소문자 무시 + 부분 일치
        return cls.objects.filter(title__icontains = keyword)

    # [1-4] 제목 순으로 정렬된 책 목록 반환
    @classmethod
    def get_books_ordered_by_title(cls) -> QuerySet['Book']:
        # ▼ TODO 1-4-① (1점): 위 함수 시그니처에 리턴 타입 힌트를 추가하세요.
        """
        제목 순으로 정렬된 책 목록 반환
        """
        # ▼ TODO 1-4-② (2점): 모든 책을 가져온 뒤 'title' 기준으로 오름차순 정렬하세요.
        #     참고:   내림차순은 '-title' 처럼 - 부호를 붙임
        return cls.objects.all().order_by('title')
