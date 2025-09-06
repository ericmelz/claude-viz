import pygame
import math
import random
import colorsys

class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-2, 2)
        self.life = 255
        self.decay = random.uniform(1, 3)
        
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= self.decay
        
        # Add some gravity and bounce
        self.vy += 0.05
        
    def draw(self, screen, time):
        if self.life > 0:
            # Create rainbow colors based on position and time
            hue = (self.x + self.y + time * 50) % 360 / 360
            rgb = colorsys.hsv_to_rgb(hue, 1.0, 1.0)
            color = (int(rgb[0] * 255), int(rgb[1] * 255), int(rgb[2] * 255))
            
            # Make particles fade out
            alpha = max(0, min(255, int(self.life)))
            size = max(1, int(self.life / 50))
            
            pygame.draw.circle(screen, color, (int(self.x), int(self.y)), size)

def main():
    pygame.init()
    
    # Set up the display
    width, height = 1200, 800
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("🌈 Cool Particle Visualization 🌈")
    clock = pygame.time.Clock()
    
    particles = []
    running = True
    time = 0
    
    print("🎨 Cool Visualization Started!")
    print("💫 Move your mouse to create particles!")
    print("🌈 Watch the rainbow magic happen!")
    print("❌ Close the window or press ESC to exit")
    
    while running:
        time += 1
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        # Get mouse position and create particles
        mouse_x, mouse_y = pygame.mouse.get_pos()
        
        # Create multiple particles at mouse position
        for _ in range(3):
            particles.append(Particle(mouse_x + random.randint(-10, 10), 
                                    mouse_y + random.randint(-10, 10)))
        
        # Create some automatic particles for extra coolness
        if time % 5 == 0:
            auto_x = width // 2 + math.sin(time * 0.02) * 200
            auto_y = height // 2 + math.cos(time * 0.03) * 150
            particles.append(Particle(auto_x, auto_y))
        
        # Update particles
        particles = [p for p in particles if p.life > 0]
        for particle in particles:
            particle.update()
        
        # Keep particle count reasonable
        if len(particles) > 500:
            particles = particles[-400:]
        
        # Draw everything
        screen.fill((10, 5, 25))  # Dark blue background
        
        # Draw some background effects
        for i in range(20):
            x = (time + i * 50) % (width + 100) - 50
            y = height // 2 + math.sin((time + i * 30) * 0.01) * 100
            color = colorsys.hsv_to_rgb((time + i * 20) % 360 / 360, 0.3, 0.8)
            color = (int(color[0] * 255), int(color[1] * 255), int(color[2] * 255))
            pygame.draw.circle(screen, color, (int(x), int(y)), 20, 2)
        
        # Draw particles
        for particle in particles:
            particle.draw(screen, time)
        
        # Draw title
        font = pygame.font.Font(None, 36)
        text = font.render("Move your mouse! ✨", True, (255, 255, 255))
        screen.blit(text, (width // 2 - text.get_width() // 2, 30))
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    print("✨ Thanks for enjoying the visualization!")

if __name__ == '__main__':
    main()
