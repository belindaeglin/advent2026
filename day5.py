from math import trunc

test_input = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]
input = ["[*7]", "[*9]", "[bksp]", "[0->9]", "[/3]", "[1->9]", "[oct]", "[3]", "[5]"]


class Stupid:
    def __init__(self):
        self._x = 0

    def press(self, button: str):
        match button:
            case "[9]":
                self.append(9)
            case "[3]":
                self.append(3)
            case "[5]":
                self.append(5)
            case "[*9]":
                self.multiply(9)
            case "[*7]":
                self.multiply(7)
            case "[/2]":
                self.divide(2)
            case "[/3]":
                self.divide(3)
            case "[1->9]":
                self.switch(1, 9)
            case "[0->9]":
                self.switch(0, 9)
            case "[oct]":
                self.oct()
            case "[bksp]":
                self.bksp()
            case _:
                raise NotImplementedError

    def append(self, input):
        self._x = int(str(self._x) + str(input))

    def multiply(self, input):
        self._x *= input

    def divide(self, input):
        self._x = trunc(self._x / input)

    def switch(self, input1, input2):
        self._x = int(str(self._x).replace(str(input1), str(input2)))

    def oct(self):
        self._x = int(str(oct(self._x)[2:]))

    def bksp(self):
        if self._x < 10:
            self._x = 0
        else:
            self._x = int(str(self._x)[:-1])


def main(inx) -> int:

    possible = []

    for a in inx.__iter__():
        x = Stupid()
        x.press(a)

        possible += [x._x]
        for b in inx.__iter__():
            y = Stupid()
            y.press(a)
            y.press(b)

            possible += [y._x]

            for c in inx.__iter__():
                z = Stupid()
                z.press(a)
                z.press(b)
                z.press(c)

                possible += [z._x]
    print(set(possible))
    return sum(set(possible))


if __name__ == "__main__":
    assert main(test_input) == 4268
    print(main(input))
