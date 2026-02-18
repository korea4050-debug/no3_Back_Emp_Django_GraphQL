"""
GraphQL 엔드포인트 등록 (Strawberry + Django)

- GraphQLView : Strawberry가 제공하는 Django 뷰. POST로 오는 GraphQL 요청을 처리.
- schema : emp.schema 에서 만든 strawberry.Schema 인스턴스 (query + mutation).
- csrf_exempt : GraphQL은 보통 JSON body로 요청하므로 CSRF 토큰 없이 허용할 때 사용.
  (실서비스에서는 JWT 등 다른 인증 방식과 함께 쓰는 경우가 많음)
"""
from django.urls import path
from strawberry.django.views import GraphQLView
from .schema import schema
from django.views.decorators.csrf import csrf_exempt

urlpatterns = [
    # 모든 GraphQL 요청(query, mutation)은 이 하나의 URL로 처리됩니다.
    # 클라이언트는 POST /app/graphql/ 로 요청하고, body에 { "query": "...", "variables": {...} } 를 넣습니다.
    path("graphql/", csrf_exempt(GraphQLView.as_view(schema=schema))),
]
