from types import UnionType
from typing import Any, Generic, TypeVar, cast, get_args

from .client import JsonAPIClient
from .parser import parse
from .query import JsonAPIIncludeValue, JsonAPIQuery
from .schema import JsonAPIResourceObject
from .serializer import JsonType, serialize

T = TypeVar("T", bound=JsonAPIResourceObject)


def deserialize_resource(
    schema: type[JsonAPIResourceObject], parsed: dict[str, Any]
) -> JsonAPIResourceObject:
    if isinstance(cast("JsonAPIResourceObject", schema), UnionType):
        for schema_type in get_args(schema):
            try:
                result = cast("Any", schema_type).from_dict(parsed)
                return cast("JsonAPIResourceObject", result)
            except KeyError as e:
                last_error = e
        raise last_error

    return cast("JsonAPIResourceObject", cast("Any", schema).from_dict(parsed))


class JsonAPIResource(Generic[T]):
    def __init__(
        self,
        schema: type[JsonAPIResourceObject],
        *,
        client: JsonAPIClient,
        include: JsonAPIIncludeValue | None = None,
    ) -> None:
        self.client = client
        self.schema = schema
        self.include = include

    def get(self) -> T:
        query = JsonAPIQuery(include=self.include)
        params = query.to_request_params()
        payload = self.client.get(params)
        parsed = cast("dict[str, Any]", parse(**payload))
        return cast("T", deserialize_resource(self.schema, parsed))

    def update(self, **kwargs: list[Any] | dict[str, Any] | JsonType) -> T:
        query = JsonAPIQuery(include=self.include)
        payload = serialize(**kwargs)
        params = query.to_request_params()
        payload = self.client.put(payload, params)
        parsed = cast("dict[str, Any]", parse(**payload))
        return cast("T", deserialize_resource(self.schema, parsed))

    def delete(self) -> T:
        payload = self.client.delete()
        parsed = cast("dict[str, Any]", parse(**payload))
        return cast("T", deserialize_resource(self.schema, parsed))
