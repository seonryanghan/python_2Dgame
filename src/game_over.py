import pygame


def fell_below_screen(player_rect, screen_height):
    return player_rect.top >= screen_height


def make_overlay(size):
    overlay = pygame.Surface(size, pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 170))

    panel = pygame.Rect(0, 0, 320, 174)
    panel.center = overlay.get_rect().center
    pygame.draw.rect(overlay, (24, 31, 43), panel, border_radius=12)
    pygame.draw.rect(overlay, (248, 162, 153),
                     panel, width=2, border_radius=12)

    title = pygame.font.Font(None, 49).render("GAME OVER", True,
                                              (249, 243, 244))

    overlay.blit(title, title.get_rect(midtop=(panel.centerx, panel.top + 30)))

    retry_button = pygame.Rect(0, 0, 158, 46)
    retry_button.midbottom = (panel.centerx, panel.bottom - 28)
    pygame.draw.rect(overlay, (248, 162, 153), retry_button, border_radius=7)

    korean_font = pygame.font.match_font(
        "malgungothic,applesdgothicneo,notosanscjkkr,nanumgothic,unifont"
    )
    font = pygame.font.Font(korean_font, 24)
    label = font.render("다시하기" if korean_font else "Retry", True, (44, 23, 29))
    overlay.blit(label, label.get_rect(center=retry_button.center))
    return overlay, retry_button


def retry_requested(event, retry_button):
    if event.type == pygame.MOUSEBUTTONDOWN:
        return event.button == 1 and retry_button.collidepoint(event.pos)
