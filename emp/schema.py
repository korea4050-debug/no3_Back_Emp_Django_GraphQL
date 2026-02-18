"""
Strawberry GraphQL 스키마 정의

- @strawberry.type  : 클라이언트에게 "조회 결과"로 내려줄 타입 (출력용)
- @strawberry.input : 클라이언트가 "생성/수정" 시 보내는 입력 타입
- Query   : 조회 전용 (GET 역할). 필드는 @strawberry.field 로 정의
- Mutation: 생성/수정/삭제 (POST/PUT/DELETE 역할). 필드는 @strawberry.mutation
- strawberry.Schema : Query + Mutation 을 하나의 GraphQL 스키마로 묶어서 뷰에 전달
"""
from typing import List

import strawberry
from .models import EmployeeModel


# ---------------------------------------------------------------------------
# 출력 타입 (Response 타입)
# ---------------------------------------------------------------------------
# @strawberry.type : 이 클래스는 GraphQL "타입"으로 노출됨.
# 클라이언트가 query/mutation 결과로 받게 되는 필드들을 정의합니다.
# (입력용이 아니라 "응답용"이므로 id 포함)
@strawberry.type
class Employee:
    id: str
    name: str
    age: int
    job: str
    language: str
    pay: int


# ---------------------------------------------------------------------------
# 입력 타입 (Request body 역할)
# ---------------------------------------------------------------------------
# @strawberry.input : 생성(create) / 수정(update) 시 클라이언트가 보내는 데이터 형태.
# "응답"에는 쓰이지 않고, mutation 인자로만 사용됩니다.
# 보통 id 는 제외 (생성 시 서버가 부여하므로)
@strawberry.input
class EmployeeInput:
    name: str
    age: int
    job: str
    language: str
    pay: int


# ---------------------------------------------------------------------------
# Query — 조회 전용 (읽기)
# ---------------------------------------------------------------------------
# GraphQL의 Query = "데이터를 읽을 때만" 사용.
# 각 필드는 @strawberry.field 로 정의하고, 반환 타입을 명시합니다.
@strawberry.type
class Query:
    # 예: 클라이언트에서 { employees { id name age } } 로 호출 가능
    @strawberry.field
    def employees(self) -> List[Employee]:
        # DB에서 모든 직원 데이터 조회
        employees = EmployeeModel.objects.all()
        return [
            Employee(
                id=employee.id,
                name=employee.name,
                age=employee.age,
                job=employee.job,
                language=employee.language,
                pay=float(employee.pay),
            )
            for employee in employees
        ]


# ---------------------------------------------------------------------------
# Mutation — 생성/수정/삭제 (쓰기)
# ---------------------------------------------------------------------------
# GraphQL의 Mutation = "데이터를 변경할 때" 사용 (생성/수정/삭제).
# 각 메서드는 @strawberry.mutation 으로 정의합니다.
@strawberry.type
class Mutation:
    # 생성: createEmployee(input: { name, age, job, language, pay })
    @strawberry.mutation
    def createEmployee(self, input: EmployeeInput) -> Employee:
        # 새 Employee 객체 생성
        employee = EmployeeModel(
            name=input.name,
            age=input.age,
            job=input.job,
            language=input.language,
            pay=input.pay
        )
        employee.save()

        return Employee(**employee.__dict__)

    # 수정: updateEmployee(id: "xxx", input: { ... })
    # strawberry.ID : GraphQL 스칼라 타입 ID (문자열로 주고받음)
    @strawberry.mutation
    def updateEmployee(self, id: strawberry.ID, input: EmployeeInput) -> Employee:
        # Employee 객체 조회
        try:
            employee = EmployeeModel.objects.get(pk=id)
        except EmployeeModel.DoesNotExist:
            raise ValueError("Employee not found")

        # 필드 업데이트
        employee.name = input.name
        employee.age = input.age
        employee.job = input.job
        employee.language = input.language
        employee.pay = input.pay
        employee.save()

        return employee

    # 삭제: deleteEmployee(id: "xxx") -> Boolean
    @strawberry.mutation
    def deleteEmployee(self, id: strawberry.ID) -> bool:
        # Employee 객체 삭제
        try:
            employee = EmployeeModel.objects.get(pk=id)
            employee.delete()
            return True
        except EmployeeModel.DoesNotExist:
            raise ValueError("Employee not found")


# ---------------------------------------------------------------------------
# Schema — Strawberry 진입점
# ---------------------------------------------------------------------------
# query=Query, mutation=Mutation 을 합쳐서 하나의 GraphQL 스키마로 만듦.
# 이 schema 인스턴스를 Django 뷰(GraphQLView)에 넘겨서 /graphql/ 에 연결합니다.
schema = strawberry.Schema(query=Query, mutation=Mutation)
