import pygame
import random
import math

# 파이게임 초기화
pygame.init()

# 화면 설정
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("검 강화 게임")

# 색상 정의
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BROWN = (139, 69, 19)
DARK_GRAY = (64, 64, 64)
BRONZE = (205, 127, 50)
LIGHT_GRAY = (192, 192, 192)
SHINY_GRAY = (211, 211, 211)
GOLD = (255, 215, 0)
CREAM = (255, 253, 208)
SKY_BLUE = (135, 206, 235)
LIGHT_GREEN = (144, 238, 144)
NAVY = (0, 0, 128)
RED = (255, 0, 0)
ORANGE = (255, 165, 0)
DARK_PURPLE = (75, 0, 130)
PURPLE = (128, 0, 128)
PEACH = (255, 218, 185)
DARK_RED = (139, 0, 0)
BLUE = (0, 0, 255)
BRIGHT_GRAY = (245, 245, 245)
BRIGHT_YELLOW = (255, 255, 0)
DARK_YELLOW = (204, 204, 0)

# 한글 폰트 설정
import sys
import os

# 나눔바른고딕 울트라라이트 폰트 로드
font_path = 'NanumBarunGothicUltraLight.otf'

# 폰트 설정
try:
    # NanumBarunGothicUltraLight.otf 파일이 있는 경우
    font_large = pygame.font.Font(font_path, 36)
    font_medium = pygame.font.Font(font_path, 24)
    font_small = pygame.font.Font(font_path, 20)
    print(f"폰트 로드 성공: {font_path}")
except FileNotFoundError:
    print(f"폰트 파일을 찾을 수 없습니다: {font_path}")
    print("현재 디렉토리에 'NanumBarunGothicUltraLight.otf' 파일이 있는지 확인해주세요.")
    # 대체 폰트 사용
    if sys.platform.startswith('win'):
        font_large = pygame.font.SysFont('malgun gothic', 36)
        font_medium = pygame.font.SysFont('malgun gothic', 24)
        font_small = pygame.font.SysFont('malgun gothic', 20)
    elif sys.platform.startswith('darwin'):
        font_large = pygame.font.SysFont('AppleGothic', 36)
        font_medium = pygame.font.SysFont('AppleGothic', 24)
        font_small = pygame.font.SysFont('AppleGothic', 20)
    else:
        font_large = pygame.font.SysFont('DejaVu Sans', 36)
        font_medium = pygame.font.SysFont('DejaVu Sans', 24)
        font_small = pygame.font.SysFont('DejaVu Sans', 20)
except Exception as e:
    print(f"폰트 로드 중 오류 발생: {e}")
    # 기본 시스템 폰트로 대체
    font_large = pygame.font.SysFont('arial', 36)
    font_medium = pygame.font.SysFont('arial', 24)
    font_small = pygame.font.SysFont('arial', 20)

class SwordGame:
    def __init__(self):
        self.enhancement_level = 0
        self.max_level = 21
        
        # 검 정보 (레벨별)
        self.sword_data = {
            0: {"name": "종이 검", "blade_color": WHITE, "handle_color": BROWN, "outline_color": BLACK},
            1: {"name": "나무 검", "blade_color": BROWN, "handle_color": BROWN, "outline_color": BLACK},
            2: {"name": "돌 검", "blade_color": DARK_GRAY, "handle_color": BROWN, "outline_color": BLACK},
            3: {"name": "청동 검", "blade_color": BRONZE, "handle_color": BROWN, "outline_color": BLACK},
            4: {"name": "철 검", "blade_color": LIGHT_GRAY, "handle_color": BROWN, "outline_color": BLACK},
            5: {"name": "은 검", "blade_color": SHINY_GRAY, "handle_color": BROWN, "outline_color": BLACK},
            6: {"name": "황금 검", "blade_color": GOLD, "handle_color": BROWN, "outline_color": BLACK},
            7: {"name": "플레티넘 검", "blade_color": CREAM, "handle_color": BROWN, "outline_color": BLACK},
            8: {"name": "다이아몬드 검", "blade_color": SKY_BLUE, "handle_color": BROWN, "outline_color": BLACK},
            9: {"name": "에메랄드 검", "blade_color": LIGHT_GREEN, "handle_color": BROWN, "outline_color": BLACK},
            10: {"name": "바다 검", "blade_color": NAVY, "handle_color": BROWN, "outline_color": BLACK},
            11: {"name": "불 검", "blade_color": RED, "handle_color": ORANGE, "outline_color": BLACK},
            12: {"name": "흑요석 검", "blade_color": DARK_PURPLE, "handle_color": BROWN, "outline_color": BLACK},
            13: {"name": "우주 검", "blade_color": BLACK, "handle_color": PURPLE, "outline_color": PURPLE},
            14: {"name": "블랙홀 검", "blade_color": BLACK, "handle_color": ORANGE, "outline_color": ORANGE},
            15: {"name": "너검", "blade_color": PEACH, "handle_color": BROWN, "outline_color": BLACK},
            16: {"name": "니검", "blade_color": BLACK, "handle_color": BLACK, "outline_color": BLACK},
            17: {"name": "ㄹㅈㄷ검", "blade_color": PURPLE, "handle_color": BROWN, "outline_color": BLACK},
            18: {"name": "goat검", "blade_color": (139, 0, 139), "handle_color": BROWN, "outline_color": BLACK},
            19: {"name": "무지개 검", "blade_color": "rainbow", "handle_color": BROWN, "outline_color": BLACK},
            20: {"name": "전설의 검", "blade_color": BRIGHT_GRAY, "handle_color": DARK_YELLOW, "outline_color": BRIGHT_YELLOW},
            21: {"name": "최고의 검", "blade_color": BLACK, "handle_color": BLACK, "outline_color": BLACK}
        }
        
        # 강화 성공 확률 (레벨별)
        self.success_rates = {
            0: 98, 1: 94, 2: 88, 3: 84, 4: 80, 5: 77, 6: 70, 7: 68, 8: 65, 9: 64, 10: 50,
            11: 47, 12: 43, 13: 40, 14: 36, 15: 32, 16: 25, 17: 20, 18: 16, 19: 10, 20: 3
        }
        
        self.message = ""
        self.message_timer = 0
        
    def draw_sword(self, x, y):
        sword_info = self.sword_data[self.enhancement_level]
        blade_color = sword_info["blade_color"]
        handle_color = sword_info["handle_color"]
        outline_color = sword_info["outline_color"]
        
        # 무지개 검 특별 처리
        if blade_color == "rainbow":
            colors = [RED, ORANGE, (255, 255, 0), (0, 255, 0), (0, 0, 255), (75, 0, 130), (238, 130, 238)]
            stripe_height = 120 // len(colors)
            for i, color in enumerate(colors):
                pygame.draw.rect(screen, color, (x-15, y-60+i*stripe_height, 30, stripe_height))
            blade_color = None
        
        # 검날 그리기
        if blade_color:
            # 검날 (삼각형 + 사각형)
            blade_points = [(x, y-60), (x-15, y+60), (x+15, y+60)]
            pygame.draw.polygon(screen, blade_color, blade_points)
        
        # 검날 외곽선
        blade_points = [(x, y-60), (x-15, y+60), (x+15, y+60)]
        pygame.draw.polygon(screen, outline_color, blade_points, 3)
        
        # 검 가드 (가로막)
        guard_rect = pygame.Rect(x-25, y+60, 50, 10)
        pygame.draw.rect(screen, handle_color, guard_rect)
        pygame.draw.rect(screen, outline_color, guard_rect, 2)
        
        # 손잡이
        handle_rect = pygame.Rect(x-8, y+70, 16, 40)
        pygame.draw.rect(screen, handle_color, handle_rect)
        pygame.draw.rect(screen, outline_color, handle_rect, 2)
        
        # 손잡이 끝 (원형)
        pygame.draw.circle(screen, handle_color, (x, y+115), 12)
        pygame.draw.circle(screen, outline_color, (x, y+115), 12, 2)
        
        # 21레벨은 총 모양으로 변경
        if self.enhancement_level == 21:
            self.draw_gun(x, y)
    
    def draw_gun(self, x, y):
        # 총 모양 그리기
        # 총몸
        gun_body = pygame.Rect(x-40, y-10, 80, 20)
        pygame.draw.rect(screen, BLACK, gun_body)
        pygame.draw.rect(screen, BLACK, gun_body, 2)
        
        # 총구
        barrel = pygame.Rect(x+40, y-5, 30, 10)
        pygame.draw.rect(screen, BLACK, barrel)
        pygame.draw.rect(screen, BLACK, barrel, 2)
        
        # 방아쇠 보호대
        trigger_guard = pygame.Rect(x-10, y+10, 20, 15)
        pygame.draw.rect(screen, BLACK, trigger_guard)
        pygame.draw.rect(screen, BLACK, trigger_guard, 2)
        
        # 손잡이
        handle = pygame.Rect(x-15, y+25, 15, 30)
        pygame.draw.rect(screen, BLACK, handle)
        pygame.draw.rect(screen, BLACK, handle, 2)
    
    def draw_button(self, x, y, width, height, text, color=(200, 200, 200)):
        button_rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(screen, color, button_rect)
        pygame.draw.rect(screen, BLACK, button_rect, 2)
        
        text_surface = font_medium.render(text, True, BLACK)
        text_rect = text_surface.get_rect(center=button_rect.center)
        screen.blit(text_surface, text_rect)
        
        return button_rect
    
    def enhance_sword(self):
        if self.enhancement_level >= self.max_level:
            self.message = "이미 최고 레벨입니다!"
            self.message_timer = 120
            return
        
        success_rate = self.success_rates.get(self.enhancement_level, 0)
        
        if random.randint(1, 100) <= success_rate:
            # 강화 성공
            self.enhancement_level += 1
            self.message = f"강화 성공! {self.sword_data[self.enhancement_level]['name']}이 되었습니다!"
            self.message_timer = 120
        else:
            # 강화 실패
            self.enhancement_level = 0
            self.message = "강화 실패! 처음으로 돌아갑니다..."
            self.message_timer = 120
    
    def get_current_sword_name(self):
        base_name = self.sword_data[self.enhancement_level]["name"]
        if self.enhancement_level > 0:
            return f"{base_name} +{self.enhancement_level}"
        return base_name
    
    def draw(self):
        screen.fill(WHITE)
        
        # 제목
        title = font_large.render("검 강화 게임", True, BLACK)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 30))
        
        # 검 그리기
        sword_x = WIDTH // 2
        sword_y = 200
        self.draw_sword(sword_x, sword_y)
        
        # 검 이름
        sword_name = self.get_current_sword_name()
        name_surface = font_medium.render(sword_name, True, BLACK)
        screen.blit(name_surface, (WIDTH//2 - name_surface.get_width()//2, 350))
        
        # 현재 강화 성공 확률 표시
        if self.enhancement_level < self.max_level:
            success_rate = self.success_rates.get(self.enhancement_level, 0)
            rate_text = f"강화 성공 확률: {success_rate}%"
            rate_surface = font_small.render(rate_text, True, BLACK)
            screen.blit(rate_surface, (WIDTH//2 - rate_surface.get_width()//2, 380))
        
        # 강화하기 버튼
        button_rect = self.draw_button(WIDTH//2 - 60, 420, 120, 40, "강화하기", (150, 255, 150))
        
        # 메시지 표시
        if self.message_timer > 0:
            message_color = (0, 150, 0) if "성공" in self.message else (150, 0, 0)
            message_surface = font_medium.render(self.message, True, message_color)
            screen.blit(message_surface, (WIDTH//2 - message_surface.get_width()//2, 480))
            self.message_timer -= 1
        
        # 현재 레벨 표시
        level_text = f"현재 강화 레벨: {self.enhancement_level}"
        level_surface = font_small.render(level_text, True, BLACK)
        screen.blit(level_surface, (20, HEIGHT - 30))
        
        return button_rect

def main():
    clock = pygame.time.Clock()
    game = SwordGame()
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                
                # 버튼 클릭 체크
                button_rect = game.draw()
                if button_rect.collidepoint(mouse_pos):
                    game.enhance_sword()
        
        game.draw()
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    main()