class StringUtils:
    """
    Класс с полезными утилитами для обработки и анализа строк
    """

    def capitalize(self, string: str) -> str:
        """
        Принимает на вход текст, делает первую букву заглавной и возвращает этот же текст
        Пример: capitilize("skypro") -> "Skypro"
        """
        if string == "":
            return ""
        return string[0].upper() + string[1:]

    def trim(self, string: str) -> str:
        """
        Принимает на вход текст и удаляет пробелы в начале, если они есть
        Пример: trim("   skypro") -> "skypro"
        """
        if string == "":
            return ""
        whitespace = " "
        while string.startswith(whitespace):
            string = string[len(whitespace):]
        return string

    def to_list(self, string: str, delimiter: str = ",") -> list:
        """
        Принимает на вход текст с разделителем и возвращает список строк
        Параметры:
            string: строка для обработки
            delimiter: разделитель (по умолчанию запятая)
        Пример: to_list("a,b,c,d") -> ["a", "b", "c", "d"]
        Пример: to_list("1:2:3", ":") -> ["1", "2", "3"]
        """
        if string == "":
            return []
        return string.split(delimiter)

    def contains(self, string: str, symbol: str) -> bool:
        """
        Возвращает True, если строка содержит искомый символ и False - если нет
        Параметры:
            string: строка для поиска
            symbol: искомый символ
        Пример: contains("SkyPro", "S") -> True
        Пример: contains("SkyPro", "U") -> False
        """
        if not string or not symbol:
            return False
        return symbol in string

    def delete_symbol(self, string: str, symbol: str) -> str:
        """
        Удаляет все подстроки из переданной строки
        Параметры:
            string: строка для обработки
            symbol: искомая строка
        Пример: delete_symbol("SkyPro", "k") -> "SyPro"
        Пример: delete_symbol("SkyPro", "Pro") -> "Sky"
        """
        if not string:
            return ""
        if not symbol:
            return string
        return string.replace(symbol, "")

    def starts_with(self, string: str, symbol: str) -> bool:
        """
        Возвращает True, если строка начинается с заданного символа и False - если нет
        Параметры:
            string: строка для проверки
            symbol: искомый символ
        Пример: starts_with("SkyPro", "S") -> True
        Пример: starts_with("SkyPro", "P") -> False
        """
        if not string or not symbol:
            return False
        return string.startswith(symbol)

    def end_with(self, string: str, symbol: str) -> bool:
        """
        Возвращает True, если строка заканчивается заданным символом и False - если нет
        Параметры:
            string: строка для проверки
            symbol: искомый символ
        Пример: end_with("SkyPro", "o") -> True
        Пример: end_with("SkyPro", "y") -> False
        """
        if not string or not symbol:
            return False
        return string.endswith(symbol)

    def is_empty(self, string: str) -> bool:
        """
        Возвращает True, если строка пустая и False - если нет
        Пример: is_empty("") -> True
        Пример: is_empty(" ") -> True
        Пример: is_empty("SkyPro") -> False
        """
        if not string or string.isspace():
            return True
        return False

    def list_to_string(self, lst: list, joiner: str = ", ") -> str:
        """
        Преобразует список элементов в строку с указанным разделителем
        Параметры:
            lst: список элементов
            joiner: разделитель (по умолчанию запятая с пробелом)
        Пример: list_to_string([1,2,3,4]) -> "1, 2, 3, 4"
        Пример: list_to_string(["Sky", "Pro"]) -> "Sky, Pro"
        Пример: list_to_string(["Sky", "Pro"], "-") -> "Sky-Pro"
        """
        if not lst:
            return ""
        return joiner.join(map(str, lst))