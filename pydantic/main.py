"""This is a module docstring. This will be used for the documentation of the module."""
from datetime import date
from typing import Annotated
from pydantic import BaseModel

# pydantic can be used to enforce a structure and its validations
class Person(BaseModel):
    """This is a docstring. This will be used for the documentation of the class."""
    name: str
    dob: date
    email: str

    def __init__(self, name: Annotated[str, "name of the person"],
     dob: Annotated[date, "date of birth"], email: Annotated[str, "email address"]):
        super().__init__(name=name, dob=dob, email=email)

    def print_details(self, age: Annotated[int,
     "this parameter is used to ask the user if he/she is specified age old?"]) -> str:
        """This is a docstring. This will be used for the documentation of the method."""
        return f"I am {self.name}. I was born on {self.dob}. Is my age {age} years?"


def main() -> str:
    """This is a docstring. This will be used for the documentation of the method."""
    person = Person("Afsal", date.today(), "afsal@gmail.com")
    print(person.print_details(20))
    return person.print_details(20)

if __name__ == "__main__":
    main()
