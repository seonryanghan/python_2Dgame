import pygame

# 스프라이트 시트 불러오기
sprite_sheet = pygame.image.load(
    "assets/images/player.png"
).convert_alpha()


# 플레이어 기본 설정
player_rect = pygame.Rect(100, 100, 32, 32)

# 애니메이션 정보
animations = {}
player_action = "idle"

frame_index = 0
animation_speed = 150
last_update = pygame.time.get_ticks()


# 애니메이션 프레임 추출
def load_animation():

    idle_frames = []

    for i in range(4):

        frame = sprite_sheet.subsurface(
            pygame.Rect(i * 32, 0, 32, 32)
        ).copy()

        idle_frames.append(frame)

    animations["idle"] = idle_frames


# 애니메이션 업데이트
def update_animation():

    global frame_index, last_update

    current_time = pygame.time.get_ticks()

    if current_time - last_update >= animation_speed:

        frame_index += 1

        if frame_index >= len(animations[player_action]):
            frame_index = 0

        last_update = current_time


# 플레이어 출력
def draw_player(screen):

    current_frame = animations[player_action][frame_index]

    screen.blit(current_frame, player_rect)


# 최초 애니메이션 로딩
load_animation()
