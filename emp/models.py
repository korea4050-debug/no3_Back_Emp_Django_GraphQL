from mongoengine import Document, StringField, IntField


# Create your models here.

class EmployeeModel(Document):
    name = StringField(max_length=100)
    age = IntField()
    job = StringField(max_length=100)
    language = StringField(max_length=100)
    pay = IntField()

    def __str__(self):
        return self.name
