from django.urls import path
from strawberry.django.views import GraphQLView
from .schema import schema
from django.views.decorators.csrf import csrf_exempt

urlpatterns = [
    # 其他 URL 路由
    path("graphql/", csrf_exempt(GraphQLView.as_view(schema=schema))),  # GraphQL 接口
]
