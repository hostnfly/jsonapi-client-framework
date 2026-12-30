from unittest import TestCase

from jsonapi_client.schema import JsonAPIResourceObject


class TestResourceObject(TestCase):
    def test_resource_equality(self) -> None:
        resource1 = JsonAPIResourceObject(id="123", type="movies")
        resource2 = JsonAPIResourceObject(id="123", type="movies")

        self.assertEqual(resource1, resource2)

    def test_resource_equality_different_id(self) -> None:
        resource1 = JsonAPIResourceObject(id="123", type="movies")
        resource2 = JsonAPIResourceObject(id="456", type="movies")

        self.assertNotEqual(resource1, resource2)

    def test_resource_equality_different_type(self) -> None:
        resource1 = JsonAPIResourceObject(id="123", type="movies")
        resource2 = JsonAPIResourceObject(id="123", type="theaters")

        self.assertNotEqual(resource1, resource2)

    def test_resource_equality_different_classes(self) -> None:
        class A(JsonAPIResourceObject):
            pass

        class B(JsonAPIResourceObject):
            pass

        resource1 = A(id="123", type="movies")
        resource2 = B(id="123", type="movies")

        self.assertNotEqual(resource1, resource2)
