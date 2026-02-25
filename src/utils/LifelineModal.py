from config.settings import *
from os.path import join
from utils.Button import *
from utils.PathHandler import *
from utils.LifeLine import *

class LifelineModal(pygame.sprite.Sprite):
    def __init__(self, event_manager):
        super().__init__()
        self.elements = pygame.sprite.Group()
        self.screen = pygame.display.get_surface()
        self.width, self.height = self.screen.get_size()

        self.image = pygame.image.load(resource_path(join("assets", "img", "blue_box.png"))).convert_alpha()
        self.image = pygame.transform.scale(self.image, (700, 500))
        self.rect = self.image.get_rect(center=(self.width//2, self.height//2))

        self.event_manager = event_manager
        self.interactive_elements = []
        self.click_handled = True

        self.create_overlay()
        self.display = False

        # Title
        self.title = TITLE.render("Lifelines", True, COLORS["AMBER"])
        self.title_rect = self.title.get_rect(center=(self.rect.centerx, self.rect.top + 80))

        # Setup lifeline positions inside modal
        self.shield_position = (self.rect.left + 80, self.rect.centery - 80)
        self.fifty_position = (self.rect.left + 80, self.rect.centery)
        self.switch_position = (self.rect.left + 80, self.rect.centery + 80)

        # Create lifeline objects
        self.shield_lifeline = Lifeline(self.shield_position, "shield_lifeline")
        self.fifty_fifty_lifeline = Lifeline(self.fifty_position, "fifty_fifty_lifeline")
        self.switch_lifeline = Lifeline(self.switch_position, "switch_lifeline")

        # Text descriptions next to lifelines
        self.shield_text = TEXT.render(LIFELINE_INSTRUCTIONS["SHIELD"], True, COLORS["WHITE"])
        self.shield_text_rect = self.shield_text.get_rect(midleft=(self.shield_position[0] + 50, self.shield_position[1]))

        self.fifty_text = TEXT.render(LIFELINE_INSTRUCTIONS["50/50"], True, COLORS["WHITE"])
        self.fifty_text_rect = self.fifty_text.get_rect(midleft=(self.fifty_position[0] + 50, self.fifty_position[1]))

        self.switch_text = TEXT.render(LIFELINE_INSTRUCTIONS["CHANGE_QUESTION"], True, COLORS["WHITE"])
        self.switch_text_rect = self.switch_text.get_rect(midleft=(self.switch_position[0] + 50, self.switch_position[1]))

        # Close button
        self.close_btn = Button(self.elements, (self.rect.centerx, self.rect.bottom - 50), event_manager, 'btn', 'Close')
        self.interactive_elements.append(self.close_btn)

    def create_overlay(self):
        self.overlay = pygame.Surface(self.screen.get_size())
        self.overlay.fill((0, 0, 0))
        self.overlay.set_alpha(180)

    def draw(self):
        if self.display:
            self.screen.blit(self.overlay, (0, 0))
            self.screen.blit(self.image, self.rect)
            self.screen.blit(self.title, self.title_rect)

            # Draw lifelines
            self.shield_lifeline.draw()
            self.fifty_fifty_lifeline.draw()
            self.switch_lifeline.draw()

            # Draw text descriptions
            self.screen.blit(self.shield_text, self.shield_text_rect)
            self.screen.blit(self.fifty_text, self.fifty_text_rect)
            self.screen.blit(self.switch_text, self.switch_text_rect)

            self.elements.draw(self.screen)

    def update(self):
        if self.display:
            self.elements.update()
            self.update_cursor_state()
            self.check_click()

    def show_modal(self):
        self.display = True

    def hide_modal(self):
        self.display = False

    def is_open(self):
        return self.display

    def check_click(self):
        if pygame.mouse.get_pressed()[0]:
            if not self.click_handled:
                if self.close_btn.get_rect().collidepoint(pygame.mouse.get_pos()):
                    self.hide_modal()
                self.click_handled = True
        else:
            self.click_handled = False

    def update_position(self):
        self.screen = pygame.display.get_surface()
        self.width, self.height = self.screen.get_size()
        self.rect = self.image.get_rect(center=(self.width // 2, self.height // 2))
        self.title_rect = self.title.get_rect(center=(self.rect.centerx, self.rect.top + 40))
        self.create_overlay()

        # Update lifeline positions
        self.shield_position = (self.rect.left + 80, self.rect.centery - 80)
        self.fifty_position = (self.rect.left + 80, self.rect.centery)
        self.switch_position = (self.rect.left + 80, self.rect.centery + 80)

        self.shield_lifeline.update_position(self.shield_position)
        self.fifty_fifty_lifeline.update_position(self.fifty_position)
        self.switch_lifeline.update_position(self.switch_position)

        # Update text positions
        self.shield_text_rect = self.shield_text.get_rect(midleft=(self.shield_position[0] + 50, self.shield_position[1]))
        self.fifty_text_rect = self.fifty_text.get_rect(midleft=(self.fifty_position[0] + 50, self.fifty_position[1]))
        self.switch_text_rect = self.switch_text.get_rect(midleft=(self.switch_position[0] + 50, self.switch_position[1]))

        # Update button position
        self.close_btn.update_position((self.rect.centerx, self.rect.bottom - 50))

    def update_cursor_state(self):
        for element in self.interactive_elements:
            if element.rect.collidepoint(pygame.mouse.get_pos()):
                self.event_manager.notify("change_cursor", 'hover')
                break
        else:
            self.event_manager.notify("change_cursor", 'default')
