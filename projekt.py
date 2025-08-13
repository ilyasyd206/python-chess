import tkinter as tk
from tkinter import *
import logic

class Figures:
    def __init__(self,all):
        self.all = all

class Main:

    def __init__(self, master, row, column):
        self.row = row
        self.column = column
        self.tile_text = ''
        self.label = Label(master, height=int(Main.rect_length), width=Main.rect_length * 2, borderwidth=2, relief="solid")
        self.label.grid(row=row, column=column)
        self.label.bind('<Button-1>', self.press_tile)
        Main.tile_list.append(self)
        self.root = master
        self.seconds_player1 = 300
        self.seconds_player2 = 300
        self.timer_label_player1 = Label(master, text="05:00", font=("Helvetica", 24))
        self.timer_label_player1.grid(row=7, column=9)

        self.start_button_player1 = Button(master, text="Start", command=self.start_timer_player1)
        self.start_button_player1.grid(row=4, column=9)

        self.stop_button_player1 = Button(master, text="Stop", command=self.stop_timer_player1, state=tk.DISABLED)
        self.stop_button_player1.grid(row=6, column=9)

        self.notif_pre_1 = Label(master, text="Player 1 timer", font=("Helvetica", 18))
        self.notif_pre_1.grid(row=6, column=10)

        self.timer_label_player2 = Label(master, text="05:00", font=("Helvetica", 24))
        self.timer_label_player2.grid(row=0, column=9)

        self.stop_button_player2 = Button(master, text="Stop", command=self.stop_timer_player2, state=tk.DISABLED)
        self.stop_button_player2.grid(row=1, column=9)

        self.notif_pre_2 = Label(master, text="Player 2 timer", font=("Helvetica", 18))
        self.notif_pre_2.grid(row=1, column=10)

        self.statistics_button = Button(master, text="Statistics", command=self.text_file_reader)
        self.statistics_button.grid(row=4, column=11)
        self.is_running_player1 = False
        self.is_running_player2 = False

    is_game_active = True
    rect_length = 6
    clicked_piece = None
    chosen_tile = None
    tile_list = []
    inp = ['', '']

    def set_board(self):
        Main.change_board_direction(Main)
        Main.set_tile_colors(Main)
        for tile in Main.tile_list:
            tile.set_tile()

    def change_board_direction(self):
        for tile in Main.tile_list:
            tile.row = 7 - tile.row



    def press_tile (self, event):
        if Main.is_game_active == False:
            return False
        if self.label['background'] == 'green':
            outp = [str(self.row),str(self.column)]
            is_gаme_over = logic.game_turn(logic.turn, Main.inp, outp)
            logic.turn = logic.change_turn(logic.turn)
            self.set_tile()
            if self.match_piece_to_tile() != None and self.match_piece_to_tile().player == logic.turn:
                self.match_piece_to_tile().status = False

            Main.chosen_tile.set_tile()
            Main.set_board(Main)
            Main.clicked_piece = None


        if self.match_piece_to_tile() == None:
            Main.chosen_tile = self
            Main.clicked_piece = self.match_piece_to_tile()
            self.highlight_possible_moves()

        elif self.match_piece_to_tile().player == logic.turn and self.match_piece_to_tile().status == True:

            Main.inp[0] = str(self.row)
            Main.inp[1] = str(self.column)
            Main.chosen_tile.set_tile()
            Main.chosen_tile = self
            Main.clicked_piece = self.match_piece_to_tile()
            self.highlight_possible_moves()

        else:
            self.stop_button_player2.config(state=tk.DISABLED)
            self.stop_button_player1.config(state=tk.DISABLED)
            self.start_button_player1.config(state=tk.DISABLED)
            Main.is_game_active = False
            notification = Tk()
            self.label.bind('<Button-1>', self.pass_program)
            if logic.turn == '1':
                with open(" statistics.txt", "a") as file:
                    file.write("\nB")
                finish_label = Label(notification, text='Player 2 Won')

            else:
                with open(" statistics.txt", "a") as file:
                    file.write("\nW")
                finish_label = Label(notification, text='Player 1 Won')
            finish_label.pack()
            notification.mainloop()

    def pass_program(self,event):
        pass



    def set_tile(self):
        current_piece = self.match_piece_to_tile()
        if current_piece == None:
            self.label['text'] = ''
        else:
            self.label['text'] = current_piece.symbol
            if current_piece.player == '1':
                self.label['fg'] = 'white'
            else:
                self.label['fg'] = 'black'



    def match_piece_to_tile(self):
        current_piece = None
        for piece in logic.Logic.piece_list:
            if (self.row == piece.row) and (self.column == piece.column) and piece.status == True:
                current_piece = piece
                break
        return current_piece
    def find_piece_according_to_symbol(self, search_symbol):
        for piece in logic.Logic.piece_list:
            if piece.symbol == search_symbol:
                return piece

    def set_tile_colors(self):
        king1 = Main.find_piece_according_to_symbol(Main, '♔')
        king2 = Main.find_piece_according_to_symbol(Main, '♔')

        for tile in Main.tile_list:
            if ([tile.row, tile.column] == [king1.row, king1.column] and [king1.row, king1.column] in
                    logic.Logic.player_2_threatens):
                tile.label['background'] = 'orange'

            elif ([tile.row, tile.column] == [king2.row, king2.column] and [king2.row, king2.column] in
                  logic.Logic.player_1_threatens):
                tile.label['background'] = 'orange'

            elif (tile.row + tile.column) % 2 == 0:
                tile.label['background'] = 'sienna4'

            else:
                tile.label['background'] = 'sienna3'

    def text_file_reader(self):
        self.w_kolk = 0
        self.b_kolk = 0
        with open(' statistics.txt', encoding='utf-8') as file:
            for i in file:
                for j in i:
                    if 'W' in j:
                        self.w_kolk += 1
                    elif 'B' in j:
                        self.b_kolk += 1
            message = ''
            message = 'White wins' + ' ' + str(self.w_kolk) + '\n' + 'Black wins' + ' ' + str(self.b_kolk)
        notification_pre_stat = Tk()
        statistics_label = Label(notification_pre_stat, text=message)
        statistics_label.pack()
        notification_pre_stat.mainloop()

    def highlight_possible_moves(self):
        current_piece = self.match_piece_to_tile()
        Main.set_tile_colors(Main)

        if current_piece != None:

            for move in current_piece.current_potential_moves:
                move_row = move[0]
                move_column = move[1]
                for tile in Main.tile_list:
                    if tile.row == move_row and tile.column == move_column:
                        original_board = logic.Logic.board
                        orig_row = current_piece.row
                        orig_column = current_piece.column

                        current_piece.row = move_row
                        current_piece.column = move_column

                        is_there_a_piece = False
                        if logic.Logic.board[move_row][move_column] != '.':
                            dead_piece = logic.Logic.board[move_row][move_column]
                            dead_piece.status = False
                            is_there_a_piece = True

                        logic.Logic.set_board(logic.Logic)
                        logic.Logic.set_all_current_potential_moves(logic.Logic, logic.turn)

                        if logic.is_check(logic.turn) == False:
                            tile.label['background'] = 'green'

                        logic.Logic.board = original_board
                        current_piece.row = orig_row
                        current_piece.column = orig_column
                        if is_there_a_piece == True:
                            dead_piece.status = True
                        logic.Logic.set_board(logic.Logic)
                        logic.Logic.set_all_current_potential_moves(logic.Logic, logic.turn)
    def start_timer_player1(self):
        self.is_running_player1 = True
        self.start_button_player1.config(state=tk.DISABLED)
        self.stop_button_player1.config(state=tk.NORMAL)
        self.update_timer_player1()
        self.start_button_player1.pack_forget()

    def stop_timer_player1(self):
        self.is_running_player1 = False
        self.stop_button_player1.config(state=tk.DISABLED)
        self.start_timer_player2()




    def update_timer_player1(self):
        if self.is_running_player1:
            self.seconds_player1 -= 1
            minutes = self.seconds_player1 // 60
            seconds = self.seconds_player1 % 60
            time_str = f"{minutes:02d}:{seconds:02d}"
            self.timer_label_player1.config(text=time_str)
            self.root.after(1000, self.update_timer_player1)
            if self.seconds_player1 == 0:
                self.stop_button_player1.config(state=tk.DISABLED)
                self.is_running_player1 = False
                notification = Tk()
                finish_label = Label(notification, text='Player 2 Won')
                Main.is_game_active = False
                self.press_tile(self)
                finish_label.pack()
                notification.mainloop()






    def start_timer_player2(self):
        self.is_running_player2 = True
        self.stop_button_player2.config(state=tk.NORMAL)
        self.update_timer_player2()


    def stop_timer_player2(self):
        self.is_running_player2 = False
        self.stop_button_player2.config(state=tk.DISABLED)
        self.start_timer_player1()

    def update_timer_player2(self):
        if self.is_running_player2:
            self.seconds_player2 -= 1
            minutes = self.seconds_player2 // 60
            seconds = self.seconds_player2 % 60
            time_str = f"{minutes:02d}:{seconds:02d}"
            self.timer_label_player2.config(text=time_str)
            self.root.after(1000, self.update_timer_player2)
            if self.seconds_player2 == 0:
                self.stop_button_player2.config(state=tk.DISABLED)
                self.is_running_player2 = False
                notification = Tk()
                finish_label = Label(notification, text='Player 1 Won')
                Main.is_game_active = False
                self.press_tile(self)
                finish_label.pack()
                notification.mainloop()



class Program:
    def __init__(self):
        self.root = Tk()
        self.board = []
        self.x = Main.rect_length
        self.y = Main.rect_length
        self.main()


    def main(self):
        for row in range(0, 8):
            row = []
            for column in range (0, 8):
                row.append('.')
            self.board.append(row)
            row = []
        for row in range(0, 8):
            for column in range(0, 8):
                Main(self.root, row, column)

        Main.chosen_tile = Main.tile_list[0]
        Main.set_board(Main)
        self.root.mainloop()



if __name__ == '__main__':
    Program()