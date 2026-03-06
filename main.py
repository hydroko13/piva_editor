import pygame
import sys
import os

class PivaEditor:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode(((1280, 820)), vsync=1)
        self.clock = pygame.time.Clock()
        self.dt = 0
        self.done = False
        self.icon_surf = pygame.image.load(os.path.join('assets', 'icon.png'))
        brect = self.icon_surf.get_bounding_rect()
        newsurf = pygame.Surface(brect.size, pygame.SRCALPHA)
        newsurf.blit(self.icon_surf, (-brect.left, -brect.top))
        self.icon_surf = newsurf
        pygame.display.set_caption('Piva Editor')
        pygame.display.set_icon(self.icon_surf)



    def run(self):
        while not self.done:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.done = True
            self.window.fill((0, 0, 0))
            self.dt = self.clock.tick() / 1000

            pygame.display.flip()
if __name__ == '__main__':
    piva = PivaEditor()
    piva.run()
    pygame.quit()
    sys.exit()
   
