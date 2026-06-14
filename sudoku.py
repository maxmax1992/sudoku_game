import pygame as pg
import sys
from pygame.examples import cursors
from sudoku_builder import SudokuBuilder
import numpy as np

# from pygame.examples

TITLE = "Grid"
TILES_HORIZONTAL = 9
TILES_VERTICAL = 9
TILE_SIZE = 60
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 570



class SudokuRenderGrid:
    def __init__(self, surface, player):
        self.surface = surface
        self.player = player
        self.h = 9
        self.w = 9
        self.font = pg.font.Font(None, 80)
        self.builder = SudokuBuilder()

        self.true_grid_solved = None

        self.create_new()
    

    def create_new(self) -> bool:
        self.true_grid_solved = self.builder.build_sudoku()
        self.grid = [[""] * 9 for _ in range(9)]
        for i in range(len(self.true_grid_solved)):
            for j in range(len(self.true_grid_solved[1])):
                if np.random.random() < 0.3:
                    self.grid[i][j] = self.true_grid_solved[i][j]
        

    def solve_all(self) -> bool:
        for i in range(9):
            for j in range(9):
                self.grid[i][j] = self.true_grid_solved[i][j]

    def all_numbers_filled(self) -> bool:
        for i in range(9):
            for j in range(9):
                if self.grid[i][j] == "":
                    return False
        return True
    
    def is_win(self) -> bool:
        horiz_checker = {i: [0] * 10 for i in range(9)}
        vert_checker = {i: [0] * 10 for i in range(9)}
        inner_checker = {(x, y): [0] * 10 for x in range(3) for y in range(3)}        
        for i in range(9):
            for j in range(9):
                num = int(self.grid[i][j])
                can_place = horiz_checker[i][num] == 0 and \
                    vert_checker[j][num] == 0 and \
                    inner_checker[(i // 3, j // 3)][num] == 0 
                # print(i, j, num, can_place)
                if can_place:
                    horiz_checker[i][num] = 1
                    vert_checker[j][num] = 1
                    inner_checker[(i // 3, j // 3)][num] = 1
                else:
                    return False
        return True

    def get_value_at_coord(self, x, y):
        return str(self.grid[x][y])

class Player:
    def __init__(self, surface, sudoku_grid=None):
        self.surface = surface
        self.pos = (30, 30)
        self.is_selected = False
        self.is_selected_center = (0, 0)
        self.number_font = pg.font.Font(None, 24)
        self.sudoku_render_grid: SudokuRenderGrid = sudoku_grid

    def set_sudoku_grid_value(self, num):
        if self.is_selected:
            x_grid = (self.pos[0]) // 60
            y_grid = ((self.pos[1]) // 60) - 1
            self.sudoku_render_grid.grid[x_grid][y_grid] = str(num)
            text = self.number_font.render(str(num), True, (255, 10, 10))
            textpos = text.get_rect(x=self.pos[0], y=self.pos[1])
            self.surface.blit(text, textpos)                


    def draw_rect_around_pos(self):

        c = (125, 125, 125)
        start_x = self.pos[0] - 30
        start_y = self.pos[1] - 30
        end_x = self.pos[0] + 30
        end_y = self.pos[1] + 30

        if self.is_selected:
            pg.draw.lines(
                self.surface,
                c,
                True,
                [
                    (start_x, start_y),
                    (end_x, start_y),
                    (end_x, end_y),
                    (start_x, end_y),
                ],
            )
            # pg.draw("123123")

    def draw(self):
        pg.draw.circle(self.surface, (255, 255, 255), self.pos, 40)

    def move(self, target):
        x = (60 * (target[0] // 60)) + 30
        y = (60 * (target[1] // 60)) + 30
        if y < 60:
            return

        if (x, y) == self.pos:
            self.is_selected = not self.is_selected
        else:
            self.is_selected = True
        self.pos = (x, y)


class Game:
    def __init__(self):
        pg.init()
        self.clock = pg.time.Clock()
        pg.display.set_caption(TITLE)
        self.surface = pg.display.set_mode(
            (WINDOW_WIDTH - 60, 100 + WINDOW_HEIGHT - 60)
        )
        self.loop = True
        self.can_type = False
        self.font1 = pg.font.Font(None, 24)
        self.numberFont = pg.font.Font(None, 58)
        self.mouse_pressed = False
        self.player = Player(self.surface)
        self.sudoku_grid = SudokuRenderGrid(self.surface, self.player)
        self.player.sudoku_render_grid = self.sudoku_grid
        self.is_won = False

    
    def main(self):
        while self.loop:
            self.grid_loop()
        pg.quit()

    def render_regenerate():
        pass

    def create_button(self, text, start_x):
        restart_button_txt = self.font1.render(text, True, (0, 0, 0))
        button = pg.draw.rect(
            self.surface,
            (180, 180, 180),
            (start_x, 0, restart_button_txt.get_width() + 5, restart_button_txt.get_height() + 10),
        )
        button_text_rect = restart_button_txt.get_rect(center=button.center)
        self.surface.blit(restart_button_txt, button_text_rect)
        return button, restart_button_txt

    def render_buttons(self):
        between_padding=30
        new_sudoku_btn, text_1 = self.create_button("Create new sudoku", 0)
        create_new_btn, text_2 = self.create_button("Solve", between_padding  + text_1.get_width())
        exit_btn, _ = self.create_button("Exit", between_padding*2  + text_1.get_width() + text_2.get_width())
        return new_sudoku_btn, create_new_btn, exit_btn
    
    def regenerate_callback(self):
        pass

    def grid_loop(self):
        self.surface.fill((0, 0, 0))
        reset_btn, solve_btn, exit_btn = self.render_buttons()

        mouse_x, mouse_y = pg.mouse.get_pos()
        # Check if button was clicked and change cursor
        if reset_btn.collidepoint(mouse_x, mouse_y):
            if pg.mouse.get_pressed()[0] == 1 and self.mouse_pressed is False:
                # reset grid
                self.sudoku_grid.create_new()
                pg.time.delay(40)
        if solve_btn.collidepoint(mouse_x, mouse_y):
            if pg.mouse.get_pressed()[0] == 1 and self.mouse_pressed is False:
                # reset grid
                print("Solving sudoku")
                self.sudoku_grid.solve_all()
                pg.time.delay(40)
        if exit_btn.collidepoint(mouse_x, mouse_y):
            if pg.mouse.get_pressed()[0] == 1 and self.mouse_pressed is False:
                # reset grid
                print("Exiting")
                sys.exit()
                pg.time.delay(40)
        

        self.mouse_pressed = pg.mouse.get_pressed()[0] == 1

        for row in range(TILES_HORIZONTAL):
            for col in range(row % 2, TILES_HORIZONTAL, 2):
                pg.draw.rect(
                    self.surface,
                    (30, 30, 30),
                    ((col) * TILE_SIZE, (row + 1) * TILE_SIZE, TILE_SIZE, TILE_SIZE),
                )
                
        for row in range(TILES_HORIZONTAL):
            for col in range(row % 2, TILES_HORIZONTAL, 2):
                if row % 3 == 0 and row > 0:
                    pg.draw.line(
                        self.surface,
                        [255, 0, 0],
                        (0, (row + 1) * TILE_SIZE),
                        (WINDOW_WIDTH, (row + 1) * TILE_SIZE),
                    )
                if col % 3 == 0:
                    pg.draw.line(
                        self.surface,
                        [255, 0, 0],
                        (col * TILE_SIZE - 1, TILE_SIZE),
                        (col * TILE_SIZE - 2, WINDOW_WIDTH),
                    )
        self.player.draw_rect_around_pos()
        if self.sudoku_grid.all_numbers_filled():
            is_won = self.sudoku_grid.is_win()
            if self.is_won != is_won:
                print("YOU WON" if self.sudoku_grid.is_win() else "YOU LOST")
                self.is_won = is_won
            

        # draw numbers
        for row in range(TILES_HORIZONTAL):
            for col in range(TILES_HORIZONTAL):
                sudoku_value_at_coord = self.sudoku_grid.get_value_at_coord(row, col)
                text = self.numberFont.render(sudoku_value_at_coord, True, (255, 0, 0))
                offset = 30
                text_pos = text.get_rect(centerx = (row) * TILE_SIZE + offset, centery = (col + 1) * TILE_SIZE + offset)
                self.surface.blit(text, text_pos)

        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.loop = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    self.player.is_selected = False
                if event.key == pg.K_1:
                    print("pressed 1")
                    self.player.set_sudoku_grid_value(1)
                elif event.key == pg.K_2:
                    self.player.set_sudoku_grid_value(2)
                elif event.key == pg.K_3:
                    self.player.set_sudoku_grid_value(3)
                elif event.key == pg.K_4:
                    self.player.set_sudoku_grid_value(4)
                elif event.key == pg.K_5:
                    self.player.set_sudoku_grid_value(5)
                elif event.key == pg.K_6:
                    self.player.set_sudoku_grid_value(6)
                elif event.key == pg.K_7:
                    self.player.set_sudoku_grid_value(7)
                elif event.key == pg.K_8:
                    self.player.set_sudoku_grid_value(8)
                elif event.key == pg.K_9:
                    self.player.set_sudoku_grid_value(9)
                elif event.key == pg.K_BACKSPACE:
                    self.player.set_sudoku_grid_value("")
            elif event.type == pg.MOUSEBUTTONUP:
                pos = pg.mouse.get_pos()
                self.player.move(pos)


        pg.display.update()


if __name__ == "__main__":
    mygame = Game()
    mygame.main()
