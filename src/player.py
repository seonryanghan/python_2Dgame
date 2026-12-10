import pygame

from . import settings as cfg


PLAYER_SHEET = "assets/sprites/player.png"

CELL = 32
ART_AREA = (7, 8, 16, 20)
SCALE = 2
SPEED = 200
JUMP_SPEED = 550
GRAVITY = 1400
MAX_FALL_SPEED = 900

rect = pygame.Rect(0, 0, 24, 36)
_remainder = pygame.Vector2()
_frames = {}

_INITIAL_STATE = {
    "grounded": False,
    "velocity_y": 0.0,
    "facing_left": False,
    "jump_pressed": False,
    "jump_held": False,
    "animation": "idle",
    "animation_time": 0.0,
}
_player_state = _INITIAL_STATE.copy()


def init(spawn_feet, sheet_path=PLAYER_SHEET):
    sheet = pygame.image.load(str(sheet_path)).convert_alpha()
    frames = {
        "idle": _load_row(sheet, row=0, count=4),
        "run": _load_row(sheet, row=2, count=8),
    }
    _frames.update({
        name: (right, [pygame.transform.flip(frame, True, False)
                       for frame in right])
        for name, right in frames.items()
    })
    reset(spawn_feet)


def _load_row(sheet, row, count):
    x, y, width, height = ART_AREA
    size = (width * SCALE, height * SCALE)
    return [
        pygame.transform.scale(
            sheet.subsurface((col * CELL + x, row * CELL + y, width, height)),
            size,
        )
        for col in range(count)
    ]


def reset(spawn_feet):
    rect.midbottom = spawn_feet
    _remainder.update(0, 0)
    _player_state.update(_INITIAL_STATE)


def handle_event(event):
    state = _player_state

    if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
        if not state["jump_held"]:
            state["jump_pressed"] = True
            state["jump_held"] = True
    elif event.type == pygame.KEYUP and event.key == pygame.K_UP:
        state["jump_held"] = False
    elif event.type == pygame.WINDOWFOCUSLOST:
        state["jump_held"] = False
        state["jump_pressed"] = False


def update(resolve_motion):
    state = _player_state
    frame_time = 1 / cfg.FPS

    keys = pygame.key.get_pressed()
    direction = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
    if direction:
        state["facing_left"] = direction < 0

    if state["jump_pressed"] and state["grounded"]:
        state["velocity_y"] = -JUMP_SPEED
        state["grounded"] = False
        _remainder.y = 0.0
    state["jump_pressed"] = False

    start_x = rect.x
    state["velocity_y"] = min(
        state["velocity_y"] + GRAVITY * frame_time,
        MAX_FALL_SPEED,
    )
    _move_step(
        direction * SPEED * frame_time,
        state["velocity_y"] * frame_time,
        resolve_motion,
    )

    if not state["grounded"]:
        animation = "air"
    elif direction and rect.x != start_x:
        animation = "run"
    else:
        animation = "idle"

    if animation != state["animation"]:
        state["animation"] = animation
        state["animation_time"] = 0.0
    else:
        state["animation_time"] += frame_time


def _move_step(x, y, resolve_motion):
    state = _player_state

    _remainder.x += x
    _remainder.y += y
    dx, dy = round(_remainder.x), round(_remainder.y)
    _remainder.x -= dx
    _remainder.y -= dy

    target_x, target_y = rect.x + dx, rect.y + dy
    moved, has_floor = resolve_motion(rect.copy(), dx, dy)
    rect.topleft = moved.topleft

    if moved.x != target_x:
        _remainder.x = 0.0
    if moved.y != target_y:
        state["velocity_y"] = 0.0
        _remainder.y = 0.0

    state["grounded"] = has_floor and state["velocity_y"] >= 0
    if state["grounded"]:
        state["velocity_y"] = 0.0
        _remainder.y = 0.0


def draw(screen):
    state = _player_state
    animation = state["animation"]
    facing_left = state["facing_left"]

    if animation == "air":
        frame = _frames["idle"][facing_left][0]
    else:
        frames = _frames[animation][facing_left]
        fps = 12 if animation == "run" else 5
        index = int(state["animation_time"] * fps) % len(frames)
        frame = frames[index]

    screen.blit(frame, frame.get_rect(midbottom=rect.midbottom))
