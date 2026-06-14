class Text(object):
    def __init__(self, name):

        self.name = name

    def __str__(self):
        return f"Text{self.name}"

    def __or__(self, other):
        return MySequence(self, other)


class MySequence(object):
    def __init__(self, *args):
        self.sequence = []
        for arg in args:
            self.sequence.append(arg)

    def __or__(self, other):
        self.sequence.append(other)
        return self

    def run(self):
        for arg in self.sequence:
            print(arg)


if __name__ == '__main__':
    a = Text("a")
    b = Text("b")
    c = Text("c")

    d = a | b | c
    d.run()
    print(type(d))
