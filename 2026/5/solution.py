import re


class Button:
    def __init__(self, label):
        self.label = label
        self.f = None

        if (match := re.search(r'\[(?P<digit>\d{1})\]', label)) is not None:
            # just a digit
            digit = int(match.group('digit'))
            self.f = lambda x : x*10 + digit
        elif (match := re.search(r'\[\*(?P<digit>\d{1})\]', label)) is not None:
            digit = int(match.group('digit'))
            self.f = lambda x : x * digit
        elif (match := re.search(r'\[\/(?P<digit>\d{1})\]', label)) is not None:
            digit = int(match.group('digit'))
            self.f = lambda x : x // digit
        elif (match := re.search(r'\[(?P<digit1>\d{1})->(?P<digit2>\d{1})\]', label)) is not None:
            digit1 = match.group('digit1')
            digit2 = match.group('digit2')
            self.f = lambda x : int(str(x).replace(digit1, digit2))
        elif (match := re.search(r'\[(oct)\]', label)) is not None:
            self.f = lambda x : int(oct(x)[2:])
        elif (match := re.search(r'\[(bksp)\]', label)) is not None:
            self.f = lambda x : x // 10
        else:
            raise ValueError(f"Invalid label: {label}")

    def __str__(self):
        return self.label

    def __repr__(self):
        return self.label


class Sequence:
    def __init__(self, other_seq: Sequence | None = None):
        self.buttons = []
        if other_seq is not None:
            for button in other_seq.buttons:
                self.buttons.append(button)

    def len(self):
        return len(self.buttons)

    def add_start(self, button):
        self.buttons.insert(0, button)

    def add_end(self, button):
        self.buttons.append(button)

    def execute(self, display):
        for button in self.buttons:
            display = button.f(display)
        return display

    def execute_limit(self, display):
        for button in self.buttons:
            display = button.f(display)
            if display > 10_000:
                return 0
        return display

    def __repr__(self):
        return str(self.buttons)
    def __str__(self):
        return str(self.buttons)


def solution1(buttons: list[Button]):
    result = {
        0: Sequence(),
    }
    for i in range(1, 4):

        for key, value in result.copy().items():
            if value.len() == i - 1:
                for b in buttons:
                    # first press button 'b' then rest of buttons from the  value:
                    new = value.execute(b.f(0))
                    if new not in result.keys():
                        result[new] = Sequence(value)
                        result[new].add_start(b)
                    # first press all buttons from the value, then button 'b':
                    new = b.f(value.execute(0))
                    if new not in result.keys():
                        result[new] = Sequence(value)
                        result[new].add_end(b)
    return result


def solution2(buttons: list[Button]):
    result = {
        0: Sequence(),
    }
    proceed = True
    i = 0

    while proceed:
         i += 1
         proceed = False
         for key, value in result.copy().items():
             if value.len() == i - 1:
                 for b in buttons:
                     # first button 'b' then buttons in value:
                     new = value.execute_limit(b.f(0))
                     if new not in result.keys() and new < 10_000:
                         result[new] = Sequence(value)
                         result[new].add_start(b)
                         proceed = True
                     # first buttons in value, then button 'b':
                     new = b.f(value.execute(0))
                     if new not in result.keys() and new < 10_000:
                         result[new] = Sequence(value)
                         result[new].add_end(b)
                         proceed = True

    return result



if __name__ == "__main__":

    # input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    input = "[oct] [bksp] [6] [*9] [1->9] [/3] [*7] [0->9] [3]"

    buttons = []
    for label in input.split(" "):
        buttons.append(Button(label))

    print ("============ PART 1 ==============")
    result = solution1(buttons)

    sum = 0
    for k in sorted(result.keys()):
        # print(f"{k}: {result[k]}")
        sum += k
    print(sum)

    print ("============ PART 2 ==============")
    result = solution2(buttons)

    sum = 0
    for k in sorted(result.keys()):
        #print(f"{k}: {result[k]}")
        sum += k
    print(sum)
