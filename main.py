class convert:

    def __init__(self, num):
        self.numbers = {
    1: "I",
    2: "II",
    3: "III",
    4: "IV",
    5: "V",
    6: "VI",
    7: "VII",
    8: "VIII",
    9: "IX",
    10: "X",
    11: "XI",
    12: "XII",
    13: "XIII",
    14: "XIV",
    15: "XV",
    16: "XVI",
    17: "XVII",
    18: "XVIII",
    19: "XIX",
    20: "XX"
}

        self.num = int(num)
       

    def a(self):
        for number, numeral in self.numbers.items():
            if self.num == int(number):
                print("The Roman numeral for this number is", numeral)

obj = convert(20)
obj.a()





