class IntegerToRoman:
    def __init__(self, number):
        self.number = number

    def convert(self):
        value_map = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
        ]

        result = ""
        num = self.number

        for value, roman_symbol in value_map:
            while num >= value:
                result += roman_symbol
                num -= value

        return result


# Create object of class and convert integer to Roman
number = 354
converter = IntegerToRoman(number)
print("Roman numeral:", converter.convert())
