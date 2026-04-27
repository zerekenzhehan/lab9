import pygame
import os

pygame.init()
pygame.mixer.init()

music_folder = 'music'
songs = [os.path.join(music_folder, f) for f in sorted(os.listdir(music_folder))
         if f.endswith(('.mp3', '.wav'))]

if not songs:
    print("No .mp3 or .wav files found in", music_folder)
    pygame.quit()
    exit()

durations = []
for song in songs:
    durations.append(pygame.mixer.Sound(song).get_length())

music_index = 0
num = len(songs)

screen = pygame.display.set_mode((1200, 700))
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

font = pygame.font.SysFont(None, 36)

done = False
clock = pygame.time.Clock()
current_times = 0
is_paused = False

def play_next():
    global music_index
    music_index = (music_index + 1) % num
    pygame.mixer.music.load(songs[music_index])
    pygame.mixer.music.play()

def play_prev():
    global music_index
    music_index = (music_index - 1) % num
    pygame.mixer.music.load(songs[music_index])
    pygame.mixer.music.play()

def get_time_str(total_secs):
    h = int(total_secs // 3600)
    m = int((total_secs % 3600) // 60)
    s = int(total_secs % 60)
    return font.render(f"{h:02d}:{m:02d}:{s:02d}", True, BLACK)

while not done:
    if durations[music_index] > 0:
        progress_ratio = current_times / durations[music_index]
        circle_x = int(200 + progress_ratio * 900)
    else:
        circle_x = 200

    if pygame.mixer.music.get_busy():
        current_times = pygame.mixer.music.get_pos() / 1000

    screen.fill(WHITE)

    song_name = os.path.basename(songs[music_index])
    screen.blit(font.render(song_name, True, BLACK), (560, 350))
    screen.blit(font.render('P = Play', True, BLACK), (30, 50))
    screen.blit(font.render('S = Stop', True, BLACK), (30, 80))
    screen.blit(font.render('N = Next track', True, BLACK), (30, 110))
    screen.blit(font.render('B = Previous', True, BLACK), (30, 140))
    screen.blit(font.render('Q = Quit', True, BLACK), (30, 170))

    for i, s in enumerate(songs):
        s0 = os.path.basename(s)
        color = (255, 0, 0) if s0 == song_name else BLACK
        x = 300 if 50 + 30 * i < 350 else 450
        screen.blit(font.render(f'{i+1}. {s0}', True, color), (x, 50 + 30 * i))

    pygame.draw.line(screen, BLACK, (200, 450), (1100, 450), 2)
    screen.blit(get_time_str(current_times), (210, 420))
    screen.blit(get_time_str(durations[music_index]), (1050, 420))
    pygame.draw.circle(screen, (255, 0, 0), (circle_x, 450), 7)
    pygame.draw.line(screen, (255, 0, 0), (200, 450), (circle_x, 450), 2)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                done = True
            elif event.key == pygame.K_p:
                if is_paused:
                    pygame.mixer.music.unpause()
                    is_paused = False
                elif not pygame.mixer.music.get_busy():
                    pygame.mixer.music.load(songs[music_index])
                    pygame.mixer.music.play()
                    pygame.mixer.music.set_endevent(pygame.USEREVENT + 1)
            elif event.key == pygame.K_s:
                if pygame.mixer.music.get_busy():
                    pygame.mixer.music.pause()
                    is_paused = True
            elif event.key == pygame.K_n:
                current_times = 0
                play_next()
                is_paused = False
            elif event.key == pygame.K_b:
                current_times = 0
                play_prev()
                is_paused = False
        elif event.type == pygame.USEREVENT + 1:
            play_next()

    pygame.display.flip()
    clock.tick(15)

pygame.quit()