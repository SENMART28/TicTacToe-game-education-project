import random


class Cell:
    def __init__(self):
        self.value = 0

    def __bool__(self):
        return self.value == 0


class TicTacToe:
    FREE_CELL = 0
    HUMAN_X = 1
    COMPUTER_O = 2
    STICKER_LIST = ['⬜', '❌', '⭕']

    def __init__(self):
        self.init()

    def init(self):
        self.pole = [[Cell() for k in range(3)] for i in range(3)]
        self.free_cells = 9

    def check_index(self, index):
        x, y = index
        if type(x) != int or type(y) != int or not (0 <= x <= 2) or not (0 <= y <= 2):
            raise IndexError('некорректно указанные индексы')

    def __getitem__(self, index):
        x, y = index
        self.check_index(index)
        return self.pole[x][y]

    def __setitem__(self, index, value):
        x, y = index
        self.check_index(index)
        self.pole[x][y].value = value
        if value != 0:
            self.free_cells -= 1

    def show(self):
        print('   1  2  3')
        for k in range(3):
            print(k + 1, end=' ')
            for i in range(3):
                print(self.STICKER_LIST[self.pole[k][i].value], end=' ')
            print()

    def human_go(self):
        x = y = -1
        flag = True
        while not (1 <= x <= 3) or not (1 <= y <= 3) or flag:
            x, y = map(int, input(
                'Введите номер клетки, в порядке (строка, колонка) начиная с (1, 1): ').split())
            flag = self[x - 1, y - 1].value
        self[x - 1, y - 1].value = self.HUMAN_X
        self.free_cells -= 1

    def computer_go(self):
        x = y = flag = True
        while flag:
            x, y = random.randint(0, 2), random.randint(0, 2)
            flag = self[x, y].value
        self[x, y].value = self.COMPUTER_O
        self.free_cells -= 1
        return x + 1, y + 1

    def check_winner(self, value):
        counter_diag1 = True
        counter_diag2 = True
        zipped_pole = list(zip(*self.pole))
        for k in range(3):
            if self.pole[k][k].value != value:
                counter_diag1 = False
            if self.pole[k][abs(k-2)].value != value:
                counter_diag2 = False
            if all(map(lambda x: x.value == value, self.pole[k])):
                return True
            if all(map(lambda x: x.value == value, zipped_pole[k])):
                return True
        return True if counter_diag1 or counter_diag2 else False

    def __bool__(self):
        if self.free_cells == 0 or self.check_winner(1) or self.check_winner(2):
            return False
        return True

    @property
    def is_human_win(self):
        return self.check_winner(1)

    @property
    def is_computer_win(self):
        return self.check_winner(2)

    @property
    def is_draw(self):
        return self.free_cells == 0


def start_game():
    game = TicTacToe()
    game.init()
    step_game = 0
    game.show()
    while game:

        if step_game % 2 == 0:
            print('-' * 30)
            print('Время вашего хода!')
            game.human_go()
        else:
            print('-' * 30)
            comp_move = game.computer_go()
            print('Ход компьютера:', comp_move[0], comp_move[1])
            game.show()

        step_game += 1

    game.show()
    print()
    print('\nВрмея подводить итоги!')
    if game.is_human_win:
        print("Поздравляем! Вы победили!")
    elif game.is_computer_win:
        print("Все получится, со временем")
    else:
        print("Ничья.")
        
if __name__ == '__main__':
    print('SENMART28: Здравствуй, это моя вторая игра для практики и изучения ООП в python')
    print('Надеюсь ты насладишься этой простой консольной игрой<3')
    print('-' * 30)
    start_game()