from dataclasses import dataclass

from dataclasses_json import dataclass_json


@dataclass_json
@dataclass
class JsonAPIResourceObject:
    id: str
    type: str

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.id == other.id
            and self.type == other.type
        )


@dataclass_json
@dataclass
class JsonAPIResourceIdentifier(JsonAPIResourceObject):
    pass


@dataclass_json
@dataclass
class JsonAPIError:
    status: str
    detail: str
    code: str
