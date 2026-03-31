import pygame
import sys
import os
from room import Room
from tkinter.filedialog import askopenfilename
from tile import Tile

pygame.init()


win_size = (1280, 720)
tile_size = 32

window = pygame.display.set_mode(win_size, vsync=1)
clock = pygame.time.Clock()

myfont1 = pygame.font.Font(os.path.join('assets', 'Tiny5-Regular.ttf'), 28)
myfont2 = pygame.font.Font(os.path.join('assets', 'Tiny5-Regular.ttf'), 32)

class TextButton:
    def __init__(self, text, pos, callback, data=None):
        self.text = text
        self.pos = pos
        self.data = data
        self.shake_offset = (0, 0)
        self.shake_tick = 0
        self.shake_strength = 0
        self.rendered_text = myfont1.render(text, False, (255, 255, 255))
        self.rendered_text_larger = myfont2.render('[ ' + text + ' ]', False, (255, 255, 255))
        self.callback = callback

    def process_click(self):
        rect = self.rendered_text.get_rect(center=self.pos)
        hovered = rect.collidepoint(pygame.mouse.get_pos())
        if hovered:
            self.callback(self)


    def draw(self, surf):
        rect = self.rendered_text.get_rect(center=self.pos)
        hovered = rect.collidepoint(pygame.mouse.get_pos())
        if hovered:
            surf.blit(self.rendered_text_larger, self.rendered_text_larger.get_rect(center=(self.pos[0], self.pos[1])))
        else:
            surf.blit(self.rendered_text, rect)

class TextLabel:
    def __init__(self, text, pos):
        self.text = text
        self.pos = pos
        self.rendered_text = myfont1.render(text, False, (255, 255, 255))


    def draw(self, surf):
        rect = self.rendered_text.get_rect(center=self.pos)
        surf.blit(self.rendered_text, rect)

class TextInput:
    def __init__(self, pos):
        self.text = ""
        self.pos = pos
        self.rect = pygame.Rect(self.pos[0] - 220, self.pos[1]-22, 220*2, 22*2)
        self.focused = False
        self.cursor_blink_tick = 0
        self.cursor_blink_mode = False
        
    def process_keydown(self, event):
        if self.focused:
            if event.key == pygame.K_a:
                self.text += 'a'
            elif event.key == pygame.K_b:
                self.text += 'b'
            elif event.key == pygame.K_c:
                self.text += 'c'
            elif event.key == pygame.K_d:
                self.text += 'd'
            elif event.key == pygame.K_e:
                self.text += 'e'
            elif event.key == pygame.K_f:
                self.text += 'f'
            elif event.key == pygame.K_g:
                self.text += 'g'
            elif event.key == pygame.K_h:
                self.text += 'h'
            elif event.key == pygame.K_i:
                self.text += 'i'
            elif event.key == pygame.K_j:
                self.text += 'j'
            elif event.key == pygame.K_k:
                self.text += 'k'
            elif event.key == pygame.K_l:
                self.text += 'l'
            elif event.key == pygame.K_m:
                self.text += 'm'
            elif event.key == pygame.K_n:
                self.text += 'n'
            elif event.key == pygame.K_o:
                self.text += 'o'
            elif event.key == pygame.K_p:
                self.text += 'p'
            elif event.key == pygame.K_q:
                self.text += 'q'
            elif event.key == pygame.K_r:
                self.text += 'r'
            elif event.key == pygame.K_s:
                self.text += 's'
            elif event.key == pygame.K_t:
                self.text += 't'
            elif event.key == pygame.K_u:
                self.text += 'u'
            elif event.key == pygame.K_v:
                self.text += 'v'
            elif event.key == pygame.K_w:
                self.text += 'w'
            elif event.key == pygame.K_x:
                self.text += 'x'
            elif event.key == pygame.K_y:
                self.text += 'y'
            elif event.key == pygame.K_z:
                self.text += 'z'
            elif event.key == pygame.K_SPACE:
                self.text += ' '
            elif event.key == pygame.K_MINUS:
                if event.mod & pygame.KMOD_SHIFT:
                    self.text += '_'
                else:
                    self.text += '-'
            elif event.key == pygame.K_0:
                self.text += '0'
            elif event.key == pygame.K_1:
                self.text += '1'
            elif event.key == pygame.K_2:
                self.text += '2'
            elif event.key == pygame.K_3:
                self.text += '3'
            elif event.key == pygame.K_4:
                self.text += '4'
            elif event.key == pygame.K_5:
                self.text += '5'
            elif event.key == pygame.K_6:
                self.text += '6'
            elif event.key == pygame.K_7:
                self.text += '7'
            elif event.key == pygame.K_8:
                self.text += '8'
            elif event.key == pygame.K_9:
                self.text += '9'


            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]          
     
     


    def process_click(self):
        mp = pygame.mouse.get_pos()
        if self.rect.collidepoint(mp):
            self.focused = True
        else:
            self.focused = False    

    def draw(self, surf, dt):

        if self.focused:
            if self.cursor_blink_mode:
                self.rendered_text = myfont1.render(self.text + '_', False, (255, 255, 255))
            else:
                self.rendered_text = myfont1.render(self.text, False, (255, 255, 255))
            
            rect = self.rendered_text.get_rect(centery=self.pos[1], x=self.pos[0]-self.rect.width//2.5)
            surf.blit(self.rendered_text, rect)
            pygame.draw.rect(surf, (255, 255, 255), self.rect, 2)
            if self.cursor_blink_tick >= 0.24:
                self.cursor_blink_mode = not self.cursor_blink_mode
                self.cursor_blink_tick = 0
            else:
                self.cursor_blink_tick += dt
        else:
            self.rendered_text = myfont1.render(self.text, False, (255, 255, 255))
            rect = self.rendered_text.get_rect(centery=self.pos[1], x=self.pos[0]-self.rect.width//2.5)
            surf.blit(self.rendered_text, rect)
            pygame.draw.rect(surf, (255, 255, 255), self.rect, 2)
        

            


def empty_func(btn):
    pass

def add_tile_callback(btn):
    global tiles
    fp = askopenfilename(filetypes=[('Image files', ['*.png', '*.jpg', '.jpeg'])])
    if fp != '':
        tileimg = pygame.image.load(fp)

        scaled_image = pygame.transform.scale(tileimg, (tile_size, tile_size))
        max_id = -1
        for tileid, tile in tiles.items():
            if tileid > max_id:
                max_id = tileid
        new_tile_id = max_id + 1
        tiles[new_tile_id] = Tile(scaled_image, new_tile_id)

def add_new_room_callback(btn):
    global enter_newroom_name_menu, enter_newroom_name_menu_input, in_normal_menu_state
    enter_newroom_name_menu = True
    in_normal_menu_state = False
    enter_newroom_name_menu_input.text = ""
    enter_newroom_name_menu_input.focused = False
    enter_newroom_name_menu_input.cursor_blink_mode = False
    enter_newroom_name_menu_input.cursor_blink_tick = 0

def select_room_btn_callback(btn):
    global rooms, selected_room

    selected_room = btn.data

    
def confirm_room_name_callback(btn):
    global enter_newroom_name_menu_input, enter_newroom_name_menu, rooms, in_normal_menu_state

    max_room_id = -1
    for room in rooms:
        if room.id > max_room_id:
            max_room_id = room.id
    new_room_id = max_room_id + 1

    if len(room_buttons) == 0:
        room_buttons.append(TextButton(enter_newroom_name_menu_input.text, (130, 190), select_room_btn_callback, new_room_id))
    else:
        room_buttons.append(TextButton(enter_newroom_name_menu_input.text, (130, room_buttons[-1].pos[1] + 35), select_room_btn_callback, new_room_id))
    
    rooms.append(Room(pygame.Rect(0, 0, tile_size*2, tile_size*2), enter_newroom_name_menu_input.text, new_room_id))
    enter_newroom_name_menu = False
    in_normal_menu_state = True
    enter_newroom_name_menu_input.text = ""
    enter_newroom_name_menu_input.focused = False
    enter_newroom_name_menu_input.cursor_blink_mode = False
    enter_newroom_name_menu_input.cursor_blink_tick = 0

def back_from_roomname_menu_callback(btn):
    global enter_newroom_name_menu, enter_newroom_name_menu_input, in_normal_menu_state
    enter_newroom_name_menu = False
    in_normal_menu_state = True
    enter_newroom_name_menu_input.text = ""
    enter_newroom_name_menu_input.focused = False
    enter_newroom_name_menu_input.cursor_blink_mode = False
    enter_newroom_name_menu_input.cursor_blink_tick = 0

def switch_edit_mode(btn):
    global edit_mode, switch_mode_btn
    if edit_mode == 'room':
        edit_mode = 'tile'
        switch_mode_btn = TextButton('Switch to room mode', (win_size[0]/2, 80), switch_edit_mode)
    elif edit_mode == 'tile':
        edit_mode = 'room'
        switch_mode_btn = TextButton('Switch to tile mode', (win_size[0]/2, 80), switch_edit_mode)

room_buttons = []
camera_pos = (0, 0)
camera_zoom = 1
selected_room = None
in_normal_menu_state = True
edit_mode = 'room'
tiles = {}
selected_tile_id = None
rooms = []
new_room_btn = TextButton("New room", (160, 140), add_new_room_callback)
enter_newroom_name_menu = False
enter_newroom_name_menu_ok_btn = TextButton("Okay", (win_size[0]/2 - 87, win_size[1]/2 + 160), confirm_room_name_callback)
enter_newroom_name_menu_cancel_btn = TextButton("Cancel", (win_size[0]/2 + 87, win_size[1]/2 + 160), back_from_roomname_menu_callback)
enter_newroom_name_menu_label = TextLabel("Enter the room name.", (win_size[0]/2, win_size[1]/2 - 200))
enter_newroom_name_menu_input = TextInput((win_size[0]/2, win_size[1]/2))
add_tile_btn = TextButton('Add tile',  (win_size[0]-110, 90), add_tile_callback)
switch_mode_btn = TextButton('Switch to tile mode', (win_size[0]/2, 80), switch_edit_mode)

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == pygame.BUTTON_LEFT:
                if in_normal_menu_state:

                    for btn in room_buttons:
                        btn.process_click()
                    new_room_btn.process_click()
                    switch_mode_btn.process_click()
                        
                if enter_newroom_name_menu:
                    enter_newroom_name_menu_ok_btn.process_click()
                    enter_newroom_name_menu_cancel_btn.process_click()
                    enter_newroom_name_menu_input.process_click()

                if edit_mode == 'tile' and in_normal_menu_state:
                    add_tile_btn.process_click()
                    mp = pygame.mouse.get_pos()
                    for idx, pair in enumerate(tiles.items()):
                        
                        image = pair[1].img
                        tile_id = pair[0]
                        scaled_image = pygame.transform.scale(image, (100, 100))
                        rect = scaled_image.get_rect(center=(win_size[0]-110, 250 + idx * 128))
                        if rect.collidepoint(mp):
                            selected_tile_id = tile_id

                    if selected_tile_id != None:
                        for roomidx, room in enumerate(rooms):
                            offset_bounds = room.bounds.move(-camera_pos[0], -camera_pos[1])
                            offset_bounds.x *= camera_zoom
                            offset_bounds.y *= camera_zoom
                            offset_bounds.x += (win_size[0] / 2)
                            offset_bounds.y += (win_size[1] / 2)

                            offset_bounds.width *= camera_zoom
                            offset_bounds.height *= camera_zoom


                            if room.id == selected_room:
                                tilex = (mp[0] - offset_bounds.x) // (offset_bounds.width / (room.bounds.width / tile_size))
                                tiley = (mp[1] - offset_bounds.y) // (offset_bounds.height / (room.bounds.height / tile_size))
                                if tilex >= 0 and tilex < (room.bounds.width / tile_size):
                                    if tiley >= 0 and tiley < (room.bounds.height / tile_size):
                                        rooms[roomidx].tiles_placed.append(((tilex, tiley), selected_tile_id))
                                        break
                                

        if event.type == pygame.KEYDOWN:
            if enter_newroom_name_menu:
                enter_newroom_name_menu_input.process_keydown(event)
            if in_normal_menu_state:
                if event.key == pygame.K_z:
                    camera_zoom += 0.25
                    if camera_zoom > 8:
                        camera_zoom = 8
                elif event.key == pygame.K_x:
                    camera_zoom -= 0.25
                    if camera_zoom < 0.125:
                        camera_zoom = 0.125


            if in_normal_menu_state and edit_mode == 'room':
                if event.mod & pygame.KMOD_CTRL:
                    if event.key == pygame.K_DOWN:
                        for i, room in enumerate(rooms):
                            if room.id == selected_room:
                                rooms[i].bounds.height += tile_size
                                break
                    elif event.key == pygame.K_UP:
                        for i, room in enumerate(rooms):
                            if room.id == selected_room:
                                rooms[i].bounds.height -= tile_size
                                break
                    elif event.key == pygame.K_LEFT:
                        for i, room in enumerate(rooms):
                            if room.id == selected_room:
                                rooms[i].bounds.width -= tile_size
                                
                                break
                    elif event.key == pygame.K_RIGHT:
                        for i, room in enumerate(rooms):
                            if room.id == selected_room:
                                rooms[i].bounds.width += tile_size
                                break
                else:
                    if event.key == pygame.K_DOWN:
                        for i, room in enumerate(rooms):
                            if room.id == selected_room:
                                rooms[i].bounds.y += tile_size
                                break
                    elif event.key == pygame.K_UP:
                        for i, room in enumerate(rooms):
                            if room.id == selected_room:
                                rooms[i].bounds.y -= tile_size
                                break
                    elif event.key == pygame.K_LEFT:
                        for i, room in enumerate(rooms):
                            if room.id == selected_room:
                                rooms[i].bounds.x -= tile_size
                                break
                    elif event.key == pygame.K_RIGHT:
                        for i, room in enumerate(rooms):
                            if room.id == selected_room:
                                rooms[i].bounds.x += tile_size
                                break
                    




    dt = clock.tick() / 1000

    window.fill((0, 0, 0))

    if in_normal_menu_state:


        for room in rooms:
            offset_bounds = room.bounds.move(-camera_pos[0], -camera_pos[1])
            offset_bounds.x *= camera_zoom
            offset_bounds.y *= camera_zoom
            offset_bounds.x += (win_size[0] / 2)
            offset_bounds.y += (win_size[1] / 2)

            offset_bounds.width *= camera_zoom
            offset_bounds.height *= camera_zoom

            for tile in room.tiles_placed:
                rect = tiles[tile[1]].img.get_rect(topleft=(tile[0][0]*tile_size+room.bounds.x, tile[0][1]*tile_size+room.bounds.y)).move(-camera_pos[0], -camera_pos[1])
                rect.x *= camera_zoom
                rect.y *= camera_zoom
                rect.x += (win_size[0] / 2)
                rect.y += (win_size[1] / 2)

                rect.width *= camera_zoom
                rect.height *= camera_zoom


                window.blit(pygame.transform.scale(tiles[tile[1]].img, (rect.width, rect.height)), rect)



        for room in rooms:
            offset_bounds = room.bounds.move(-camera_pos[0], -camera_pos[1])
            offset_bounds.x *= camera_zoom
            offset_bounds.y *= camera_zoom
            offset_bounds.x += (win_size[0] / 2)
            offset_bounds.y += (win_size[1] / 2)

            offset_bounds.width *= camera_zoom
            offset_bounds.height *= camera_zoom


            if room.id == selected_room:
                if edit_mode == 'tile':
                   
                    for x in range(round((offset_bounds.width / camera_zoom) / tile_size)):
                        pygame.draw.line(window, (150, 150, 0), (x * (tile_size * camera_zoom) + offset_bounds.left, offset_bounds.top), (x * (tile_size * camera_zoom) + offset_bounds.left, offset_bounds.bottom), 1)
                    for y in range(round((offset_bounds.height / camera_zoom) / tile_size)):
                        pygame.draw.line(window, (150, 150, 0), (offset_bounds.left, y * (tile_size * camera_zoom) + offset_bounds.top), (offset_bounds.right, y * (tile_size * camera_zoom) + offset_bounds.top), 1)
                pygame.draw.rect(window, (150, 150, 0), offset_bounds, 2)



            else:
                pygame.draw.rect(window, (255, 255, 255), offset_bounds, 2)

            


        for btn in room_buttons:
            btn.draw(window)
        new_room_btn.draw(window)
        switch_mode_btn.draw(window)

    if edit_mode == 'tile' and in_normal_menu_state:
        pygame.draw.rect(window, (0, 0, 0), pygame.Rect(win_size[0]-220, 0, 220, win_size[1]))
        pygame.draw.rect(window, (255, 255, 255), pygame.Rect(win_size[0]-220, 0, 220, win_size[1]), 2)
        add_tile_btn.draw(window)

        for idx, pair in enumerate(tiles.items()):
            image = pair[1].img
            scaled_image = pygame.transform.scale(image, (100, 100))
            window.blit(scaled_image, scaled_image.get_rect(center=(win_size[0]-110, 250 + idx * 128)))


    if in_normal_menu_state and edit_mode == 'tile':
        keys = pygame.key.get_pressed()
        mods = pygame.key.get_mods()
        if keys[pygame.K_LEFT]:
            camera_pos = (camera_pos[0] - dt * 240, camera_pos[1])
        if keys[pygame.K_RIGHT]:
            camera_pos = (camera_pos[0] + dt * 240, camera_pos[1]) 
        if keys[pygame.K_UP]:
            camera_pos = (camera_pos[0], camera_pos[1] - dt * 240)
        if keys[pygame.K_DOWN]:
            camera_pos = (camera_pos[0], camera_pos[1] + dt * 240)

    if enter_newroom_name_menu:
        enter_newroom_name_menu_ok_btn.draw(window)
        enter_newroom_name_menu_cancel_btn.draw(window)
        enter_newroom_name_menu_label.draw(window)
        enter_newroom_name_menu_input.draw(window, dt)


    pygame.display.flip()


pygame.quit()
sys.exit()