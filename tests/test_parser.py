from typing import cast
from unittest import TestCase

from jsonapi_client.parser import parse

TITLE_DAS_WEISSE_BAND = "Das weiße Band - Eine deutsche Kindergeschichte"


class TestParser(TestCase):
    def test_parse(self) -> None:
        parsed = cast("dict", parse(
            data={
                "id": "1",
                "type": "movie",
                "attributes": {
                    "title": TITLE_DAS_WEISSE_BAND,
                },
                "relationships": {
                    "director": {
                        "data": {
                            "id": "1",
                            "type": "person",
                        },
                    },
                    "characters": {
                        "data": [
                            {
                                "id": "2",
                                "type": "character",
                            },
                            {
                                "id": "3",
                                "type": "character",
                            },
                        ],
                    },
                },
            },
        ))

        self.assertEqual(parsed["id"], "1")
        self.assertEqual(parsed["type"], "movie")
        self.assertEqual(parsed["title"], TITLE_DAS_WEISSE_BAND)
        self.assertEqual(parsed["director"], {"id": "1", "type": "person"})
        self.assertEqual(
            parsed["characters"],
            [
                {"id": "2", "type": "character"},
                {"id": "3", "type": "character"},
            ],
        )

    def test_parse_list(self) -> None:
        parsed = cast("list", parse(
            data=[
                {
                    "id": "1",
                    "type": "movie",
                    "attributes": {
                        "title": TITLE_DAS_WEISSE_BAND,
                    },
                },
                {
                    "id": "2",
                    "type": "movie",
                    "attributes": {
                        "title": "Funny Games",
                    },
                },
            ],
        ))

        self.assertEqual(parsed[0]["id"], "1")
        self.assertEqual(parsed[0]["type"], "movie")
        self.assertEqual(parsed[0]["title"], TITLE_DAS_WEISSE_BAND)
        self.assertEqual(parsed[1]["id"], "2")
        self.assertEqual(parsed[1]["type"], "movie")
        self.assertEqual(parsed[1]["title"], "Funny Games")

    def test_parse_without_attributes(self) -> None:
        parsed = cast("dict", parse(
            data={
                "id": "1",
                "type": "movie",
                "relationships": {
                    "director": {
                        "data": {
                            "id": "1",
                            "type": "person",
                        },
                    },
                },
            },
        ))

        self.assertEqual(parsed["id"], "1")
        self.assertEqual(parsed["type"], "movie")
        self.assertEqual(parsed["director"], {"id": "1", "type": "person"})

    def test_parse_included_recursive(self) -> None:
        parsed = cast("dict", parse(
            data={
                "id": "1",
                "type": "movie",
                "attributes": {
                    "title": TITLE_DAS_WEISSE_BAND,
                },
                "relationships": {
                    "director": {
                        "data": {
                            "id": "1",
                            "type": "person",
                        },
                    },
                    "characters": {
                        "data": [
                            {
                                "id": "2",
                                "type": "character",
                            },
                            {
                                "id": "3",
                                "type": "character",
                            },
                        ],
                    },
                },
            },
            included=[
                {
                    "id": "1",
                    "type": "person",
                    "attributes": {
                        "name": "Michael Haneke",
                    },
                    "relationships": {
                        "favorite_movie": {
                            "data": None,
                        },
                    },
                },
                {
                    "id": "2",
                    "type": "character",
                    "attributes": {
                        "name": "Eva",
                    },
                    "relationships": {
                        "movie": {
                            "data": {
                                "id": "1",
                                "type": "movie",
                            },
                        },
                        "related_character": {
                            "data": {
                                "id": "3",
                                "type": "character",
                            },
                        },
                    },
                },
                {
                    "id": "3",
                    "type": "character",
                    "attributes": {
                        "name": "Klara",
                    },
                    "relationships": {
                        "movie": {
                            "data": {
                                "id": "1",
                                "type": "movie",
                            },
                        },
                        "related_character": {
                            "data": {
                                "id": "2",
                                "type": "character",
                            },
                        },
                    },
                },
            ],
        ))

        self.assertEqual(parsed["id"], "1")
        self.assertEqual(parsed["type"], "movie")
        self.assertEqual(parsed["title"], TITLE_DAS_WEISSE_BAND)
        self.assertEqual(
            parsed["director"],
            {
                "id": "1",
                "type": "person",
                "name": "Michael Haneke",
                "favorite_movie": None,
            },
        )
        self.assertEqual(
            parsed["characters"][0],
            {
                "id": "2",
                "type": "character",
                "name": "Eva",
                "movie": parsed,
                "related_character": parsed["characters"][1],
            },
        )
        self.assertEqual(
            parsed["characters"][1],
            {
                "id": "3",
                "type": "character",
                "name": "Klara",
                "movie": parsed,
                "related_character": parsed["characters"][0],
            },
        )
