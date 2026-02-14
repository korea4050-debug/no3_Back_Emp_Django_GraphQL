from typing import List

import strawberry
from .models import EmployeeModel


# 定义输出类型
@strawberry.type
class Employee:
    id: str
    name: str
    age: int
    job: str
    language: str
    pay: int


# 定义输入类型
@strawberry.input
class EmployeeInput:
    name: str
    age: int
    job: str
    language: str
    pay: int


@strawberry.type
class Query:
    @strawberry.field
    def employees(self) -> List[Employee]:
        # 从数据库中获取所有员工数据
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


# 定义 Mutation
@strawberry.type
class Mutation:
    @strawberry.mutation
    def createEmployee(self, input: EmployeeInput) -> Employee:
        # 创建一个新的 Employee 对象
        employee = EmployeeModel(
            name=input.name,
            age=input.age,
            job=input.job,
            language=input.language,
            pay=input.pay
        )
        employee.save()

        return Employee(**employee.__dict__)

    @strawberry.mutation
    def updateEmployee(self, id: strawberry.ID, input: EmployeeInput) -> Employee:
        # 查找 Employee 对象
        try:
            employee = EmployeeModel.objects.get(pk=id)
        except EmployeeModel.DoesNotExist:
            raise ValueError("Employee not found")

        # 更新字段
        employee.name = input.name
        employee.age = input.age
        employee.job = input.job
        employee.language = input.language
        employee.pay = input.pay
        employee.save()

        return employee

    @strawberry.mutation
    def deleteEmployee(self, id: strawberry.ID) -> bool:
        # 删除 Employee 对象
        try:
            employee = EmployeeModel.objects.get(pk=id)
            employee.delete()
            return True
        except EmployeeModel.DoesNotExist:
            raise ValueError("Employee not found")


# 创建 Schema
schema = strawberry.Schema(query=Query, mutation=Mutation)
