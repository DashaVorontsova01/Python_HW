import pytest
from string_utils import StringUtils

class TestStringUtils:

        @pytest.fixture
        def utils(self):
            return StringUtils()

        # Тесты для функции capitalize
        def test_capitalize_positive(self, utils):
            """Позитивные тесты для capitilize"""
            assert utils.capitalize("skypro") == "Skypro"
            assert utils.capitalize("hello world") == "Hello world"
            assert utils.capitalize("a") == "A"

        def test_capitalize_negative(self, utils):
            """Негативные тесты для capitalize"""
            assert utils.capitalize("") == ""
            assert utils.capitalize("123") == "123"
            assert utils.capitalize(" skypro") == " skypro"

        # Тесты для функции trim
        def test_trim_positive(self, utils):
            """Позитивные тесты для trim"""
            assert utils.trim("   skypro") == "skypro"
            assert utils.trim("  hello  ") == "hello  "
            assert utils.trim(" sky pro ") == "sky pro "

        def test_trim_negative(self, utils):
            """Негативные тесты для trim"""
            assert utils.trim("") == ""
            assert utils.trim("skypro") == "skypro"
            assert utils.trim("   ") == ""

        # Тесты для функции to_list
        def test_to_list_positive(self, utils):
            """Позитивные тесты для to_list"""
            assert utils.to_list("a,b,c,d") == ["a", "b", "c", "d"]
            assert utils.to_list("1:2:3", ":") == ["1", "2", "3"]
            assert utils.to_list("hello") == ["hello"]

        def test_to_list_negative(self, utils):
            """Негативные тесты для to_list"""
            assert utils.to_list("") == []
            assert utils.to_list("   ") == ["   "]
            assert utils.to_list("a,b,c", ";") == ["a,b,c"]

        # Тесты для функции contains
        def test_contains_positive(self, utils):
            """Позитивные тесты для contains"""
            assert utils.contains("SkyPro", "S") == True
            assert utils.contains("SkyPro", "y") == True
            assert utils.contains("Hello World", " ") == True

        def test_contains_negative(self, utils):
            """Негативные тесты для contains"""
            assert utils.contains("SkyPro", "U") == False
            assert utils.contains("", "S") == False
            assert utils.contains("SkyPro", "") == False
            assert utils.contains("", "") == False

        # Тесты для функции delete_symbol
        def test_delete_symbol_positive(self, utils):
            """Позитивные тесты для delete_symbol"""
            assert utils.delete_symbol("SkyPro", "k") == "SyPro"
            assert utils.delete_symbol("SkyPro", "Pro") == "Sky"
            assert utils.delete_symbol("Hello World", " ") == "HelloWorld"

        def test_delete_symbol_negative(self, utils):
            """Негативные тесты для delete_symbol"""
            assert utils.delete_symbol("", "k") == ""
            assert utils.delete_symbol("SkyPro", "") == "SkyPro"
            assert utils.delete_symbol("SkyPro", "X") == "SkyPro"

        # Тесты для функции starts_with
        def test_starts_with_positive(self, utils):
            """Позитивные тесты для starts_with"""
            assert utils.starts_with("SkyPro", "S") == True
            assert utils.starts_with("123abc", "123") == True
            assert utils.starts_with(" hello", " ") == True

        def test_starts_with_negative(self, utils):
            """Негативные тесты для starts_with"""
            assert utils.starts_with("SkyPro", "P") == False
            assert utils.starts_with("", "S") == False
            assert utils.starts_with("SkyPro", "") == False
            assert utils.starts_with("", "") == False

        # Тесты для функции end_with
        def test_end_with_positive(self, utils):
            """Позитивные тесты для end_with"""
            assert utils.end_with("SkyPro", "o") == True
            assert utils.end_with("abc123", "123") == True
            assert utils.end_with("hello ", " ") == True

            def test_end_with_negative(self, utils):
                """Негативные тесты для end_with"""
                assert utils.end_with("SkyPro", "y") == False
                assert utils.end_with("", "o") == False
                assert utils.end_with("SkyPro", "") == False
                assert utils.end_with("", "") == False

            # Тесты для функции is_empty
            def test_is_empty_positive(self, utils):
                """Позитивные тесты для is_empty"""
                assert utils.is_empty("") == True
                assert utils.is_empty(" ") == True
                assert utils.is_empty("   ") == True

            def test_is_empty_negative(self, utils):
                """Негативные тесты для is_empty"""
                assert utils.is_empty("SkyPro") == False
                assert utils.is_empty("a") == False
                assert utils.is_empty("  hello  ") == False

            # Тесты для функции list_to_string
            def test_list_to_string_positive(self, utils):
                """Позитивные тесты для list_to_string"""
                assert utils.list_to_string([1, 2, 3, 4]) == "1, 2, 3, 4"
                assert utils.list_to_string(["Sky", "Pro"]) == "Sky, Pro"
                assert utils.list_to_string(["Sky", "Pro"], "-") == "Sky-Pro"
                assert utils.list_to_string(["a"]) == "a"

            def test_list_to_string_negative(self, utils):
                """Негативные тесты для list_to_string"""
                assert utils.list_to_string([]) == ""
                assert utils.list_to_string([""]) == ""
                assert utils.list_to_string(["a", "b"], "") == "ab"