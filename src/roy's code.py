class Member:
    def __init__(self, name):
        self.name = name

    def work(self):
        print(f'{self.name}이가 일을 열심히 합니다)


class Team:
    def __int__(self):
        self.member = []
        pass

    def hire_member(self):
        maha = Member('마하')
        judy = Member('주디')
        rachael = Member('레첼')

        self.member = [maha, judy, rachael]

        return

    def order(self):
        for member in