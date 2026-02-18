"""
직원(Employee) DB 모델 (MongoEngine)

- 이 모델은 "DB 저장 형태"를 정의합니다.
- Strawberry와의 관계: emp/schema.py 에서 EmployeeModel을 읽어서
  GraphQL 타입(Employee, EmployeeInput)으로 변환해 클라이언트에 전달합니다.
  즉, Model(DB) → Schema(GraphQL 타입) → 클라이언트 응답
"""
from mongoengine import Document, StringField, IntField


class EmployeeModel(Document):
    """직원 문서. MongoDB에 저장되는 실제 필드 정의."""
    name = StringField(max_length=100)
    age = IntField()
    job = StringField(max_length=100)
    language = StringField(max_length=100)
    pay = IntField()

    def __str__(self):
        return self.name
