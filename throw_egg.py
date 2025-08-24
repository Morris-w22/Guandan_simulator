import pygame
import random
import sys

# 初始化pygame
pygame.init()

# 屏幕设置
SCREEN_WIDTH = 1400
SCREEN_HEIGHT = 900
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("掼蛋游戏")

# 颜色定义
WHITE = (255, 255, 255)
GREEN = (0, 128, 0)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# 字体初始化
def init_fonts():
    """初始化字体"""
    fonts = {}
    try:
        # 尝试使用常见的中文字体
        chinese_fonts = [
            'SimHei',           # 黑体
            'Microsoft YaHei',  # 微软雅黑
            'SimSun',           # 宋体
            'KaiTi',            # 楷体
            'FangSong',         # 仿宋
            'Arial Unicode MS', # Mac上的字体
            'Noto Sans CJK SC', # Linux上的字体
        ]
        
        # 尝试加载中文字体
        for font_name in chinese_fonts:
            try:
                fonts['small'] = pygame.font.SysFont(font_name, 18)
                fonts['medium'] = pygame.font.SysFont(font_name, 20)
                fonts['large'] = pygame.font.SysFont(font_name, 26)
                fonts['symbol'] = pygame.font.SysFont(font_name, 16)  # 花色字体变小
                print(f"成功加载字体: {font_name}")
                return fonts
            except:
                continue
        
        # 如果中文字体都不可用，使用默认字体
        fonts['small'] = pygame.font.Font(None, 18)
        fonts['medium'] = pygame.font.Font(None, 20)
        fonts['large'] = pygame.font.Font(None, 26)
        fonts['symbol'] = pygame.font.Font(None, 16)  # 花色字体变小
        print("使用默认字体")
        
    except Exception as e:
        print(f"字体初始化失败: {e}")
        fonts['small'] = pygame.font.Font(None, 18)
        fonts['medium'] = pygame.font.Font(None, 20)
        fonts['large'] = pygame.font.Font(None, 26)
        fonts['symbol'] = pygame.font.Font(None, 16)  # 花色字体变小
    
    return fonts

# 初始化字体
fonts = init_fonts()

# 卡牌类
class Card:
    def __init__(self, suit, value):
        self.suit = suit  # 花色: 0-红桃, 1-方块, 2-梅花, 3-黑桃, 4-小王, 5-大王
        self.value = value  # 牌值: 2-10, 11-J, 12-Q, 13-K, 14-A，15-小王, 16-大王
        self.selected = False
        self.width = 70
        self.height = 100
        self.clickable_height = 30
        
    def draw(self, x, y):
        # 绘制卡牌
        color = RED if self.suit in [0, 1, 5] else BLACK
        pygame.draw.rect(screen, WHITE, (x, y, self.width, self.height))
        pygame.draw.rect(screen, BLACK, (x, y, self.width, self.height), 2)
        
        if self.selected:
            pygame.draw.rect(screen, (255, 215, 0), (x-2, y-2, self.width+4, self.height+4), 4)
        
        # 显示牌值和花色
        value_font = fonts['medium']
        suit_font = fonts['symbol']  # 使用变小的花色字体
        
        # 显示牌值
        value_str = ""
        if self.value <= 10:
            value_str = str(self.value)
        elif self.value == 11:
            value_str = "J"
        elif self.value == 12:
            value_str = "Q"
        elif self.value == 13:
            value_str = "K"
        elif self.value == 14:
            value_str = "A"
        else:
            value_str = "Joker"
            
        value_text = value_font.render(value_str, True, color)
        
        # 显示花色 - 保持原来的中文文字
        suit_str = ""
        if self.suit == 0:
            suit_str = "红桃"
        elif self.suit == 1:
            suit_str = "方块"
        elif self.suit == 2:
            suit_str = "梅花"
        elif self.suit == 3:
            suit_str = "黑桃"
        
        # 如果是大小王，只显示JOKER
        if self.suit >= 4:
            joker_text = fonts['small'].render(value_str, True, color)
            screen.blit(joker_text, (x + 8, y + 10))
        else:
            # 普通牌：数值和花色在同一行，花色字体变小并更靠近数字
            screen.blit(value_text, (x + 8, y + 10))
            if suit_str:
                suit_text = suit_font.render(suit_str, True, color)
                screen.blit(suit_text, (x + 30, y + 12))  # 调整位置，更靠近数字

# 玩家类
class Player:
    def __init__(self, name, is_human=False):
        self.name = name
        self.hand = []  # 手牌
        self.is_human = is_human
        self.hand_groups = {}  # 按牌值分组的手牌
        self.card_positions = {}  # 存储每张牌的位置信息
        
    def group_cards_by_value(self):
        """按牌值分组手牌"""
        self.hand_groups = {}
        for card in self.hand:
            if card.value not in self.hand_groups:
                self.hand_groups[card.value] = []
            self.hand_groups[card.value].append(card)
        
        for value in self.hand_groups:
            # 相同数值按照花色排序
            self.hand_groups[value].sort(key=lambda card: card.suit)
    
    def play_cards(self, cards): # 玩家出牌
        pass

    def draw_hand(self, y_position):
        """只对玩家绘制手牌，同数值的牌竖直排列"""
        if not self.hand_groups:
            self.group_cards_by_value()
        
        total_groups = len(self.hand_groups)
        group_width = 80
        start_x = (SCREEN_WIDTH - total_groups * group_width) // 2
        
        sorted_values = sorted(self.hand_groups.keys())
        self.card_positions.clear()
        
        for i, value in enumerate(sorted_values):
            cards = self.hand_groups[value]
            x_pos = start_x + i * group_width
            
            for j, card in enumerate(cards):
                y_offset = j * card.clickable_height
                card.draw(x_pos, y_position + y_offset)
                
                self.card_positions[card] = {
                    'x': x_pos,
                    'y': y_position + y_offset,
                    'click_rect': pygame.Rect(x_pos, y_position + y_offset, card.width, card.clickable_height)
                }

# 游戏类
class GuandanGame:
    def __init__(self):
        self.players = [
            Player("玩家1", True),
            Player("玩家2"),
            Player("玩家3"),
            Player("玩家4")
        ]
        self.deck = self.create_deck()
        self.current_player = 0
        self.current_cards = []  # 当前出的牌
        self.play_area_rect = pygame.Rect(SCREEN_WIDTH//2 - 250, SCREEN_HEIGHT//2 - 150, 500, 300)
        
    def create_deck(self):
        # 创建牌组
        deck = []
        for suit in range(4):
            for value in range(2, 15):
                deck.append(Card(suit, value))
                deck.append(Card(suit, value))
        for _ in range(2):
            deck.append(Card(4, 15))
            deck.append(Card(5, 16))
        return deck
    
    def shuffle_deck(self):
        # 洗牌
        random.shuffle(self.deck)
        
    def deal_cards(self):
        self.shuffle_deck()
        for i in range(len(self.deck)):
            self.players[i % 4].hand.append(self.deck[i])
            
        for player in self.players:
            # 整理各个玩家手牌
            player.hand.sort(key=lambda card: (card.value, card.suit))
            player.group_cards_by_value()
    
    def get_card_at_position(self, x, y):
        # 检测鼠标点击位置是否在牌上
        player = self.players[0]
        for card, pos_info in reversed(list(player.card_positions.items())):
            if pos_info['click_rect'].collidepoint(x, y):
                return card
        return None
    
    def get_button_at_position(self, x, y):
        """
        检测鼠标点击位置是否在按钮上
        返回: 'play' - 出牌按钮, 'pass' - 不出按钮, None - 不在按钮上
        """
        # 检测出牌按钮
        if hasattr(self, 'play_button_rect') and self.play_button_rect.collidepoint(x, y):
            return 'play'
        
        # 检测不出按钮
        if hasattr(self, 'pass_button_rect') and self.pass_button_rect.collidepoint(x, y):
            return 'pass'
        
        return None
    
    def check_cards(self): 
        # 存在出牌时检查牌型
        if not self.current_cards:
            return False
            
        self.selected_count = len(self.current_cards)
        card_values = sorted([card.value for card in self.current_cards])
        
        # 单张、对子、三张、炸弹
        if self.selected_count <= 8 and len(set(card_values)) == 1:
            return True
        
        # 天王炸（大小王各两张）
        elif self.selected_count == 4 and sorted(card_values) == [15, 15, 16, 16]:
            return True
        
        # 顺子（5张连续的单牌）
        elif (self.selected_count == 5 and 
            len(set(card_values)) == 5):
            
            # 处理A作为1的特殊情况
            normalized_values = []
            for value in card_values:
                if value == 14:  # A
                    normalized_values.append(1)   # A可以作为1
                    normalized_values.append(14)  # 同时也保留原来的14
                else:
                    normalized_values.append(value)
            
            normalized_values = sorted(normalized_values)
            
            # 检查是否连续（考虑A作为1的情况）
            is_straight = False
            for i in range(len(normalized_values) - 4):
                if (normalized_values[i+4] - normalized_values[i] == 4 and
                    len(set(normalized_values[i:i+5])) == 5):
                    is_straight = True
                    break
            
            # 特别检查A2345的情况
            if {1, 2, 3, 4, 5}.issubset(set(normalized_values)):
                is_straight = True
            
            return is_straight and max(card_values) <= 14

        # 连对（3对连续的牌对）
        elif (self.selected_count == 6 and
            len(set(card_values)) == 3):
            
            # 处理A作为1的特殊情况
            unique_values = sorted(list(set(card_values)))
            normalized_unique = []
            for value in unique_values:
                if value == 14:  # A
                    normalized_unique.append(1)
                    normalized_unique.append(14)
                else:
                    normalized_unique.append(value)
            
            normalized_unique = sorted(normalized_unique)
            
            # 检查是否连续（考虑A作为1的情况）
            is_consecutive = False
            for i in range(len(normalized_unique) - 2):
                if (normalized_unique[i+2] - normalized_unique[i] == 2 and
                    len(set(normalized_unique[i:i+3])) == 3):
                    is_consecutive = True
                    break
            
            # 特别检查A23连对的情况
            if {1, 2, 3}.issubset(set(normalized_unique)):
                is_consecutive = True
            
            if is_consecutive and max(unique_values) <= 14:
                # 检查每个点数是否都是两张
                from collections import Counter
                value_count = Counter(card_values)
                return all(count == 2 for count in value_count.values())
            return False

        # 钢板（连续的两个三张，如333444）
        elif (self.selected_count == 6 and
            len(set(card_values)) == 2):
            
            from collections import Counter
            value_count = Counter(card_values)
            counts = list(value_count.values())
            
            # 检查是否是两个三张
            if all(count == 3 for count in counts):
                unique_values = sorted(list(set(card_values)))
                
                # 处理A作为1的特殊情况
                normalized_unique = []
                for value in unique_values:
                    if value == 14:  # A
                        normalized_unique.append(1)
                        normalized_unique.append(14)
                    else:
                        normalized_unique.append(value)
                
                normalized_unique = sorted(normalized_unique)
                
                # 检查是否连续（考虑A作为1的情况）
                is_consecutive = False
                for i in range(len(normalized_unique) - 1):
                    if normalized_unique[i+1] - normalized_unique[i] == 1:
                        is_consecutive = True
                        break
                
                # 特别检查A2钢板的情况
                if {1, 2}.issubset(set(normalized_unique)):
                    is_consecutive = True
                
                return is_consecutive and max(unique_values) <= 14
            
            return False
            
        # 三带二（三张相同加两张相同）
        elif (self.selected_count == 5 and
            len(set(card_values)) == 2):
            from collections import Counter
            value_count = Counter(card_values)
            counts = list(value_count.values())
            return sorted(counts) == [2, 3]
        
        return False
        
    def draw_game(self, player):
        screen.fill(GREEN)        
        # 绘制玩家手牌
        self.players[0].draw_hand(SCREEN_HEIGHT - 300)
        
        # 绘制机器人手牌数量
        for i in range(1, 4):
            text = fonts['large'].render(f"{len(self.players[i].hand)}张", True, WHITE)
            if i == 1:
                screen.blit(text, (SCREEN_WIDTH - 80, SCREEN_HEIGHT // 2))
            elif i == 2:
                screen.blit(text, (SCREEN_WIDTH // 2 - 20, 50))
            else:
                screen.blit(text, (50, SCREEN_HEIGHT // 2))

        # 如果是玩家回合，绘制按钮
        if player % 4 == 0:
            button_width, button_height = 120, 50
            button_margin = 20
            
            # 不出按钮
            self.pass_button_rect = pygame.Rect(
                SCREEN_WIDTH - button_width - button_margin,
                SCREEN_HEIGHT - button_height - button_margin,
                button_width,
                button_height
            )
            pygame.draw.rect(screen, (200, 50, 50, 200), self.pass_button_rect, border_radius=10)
            pygame.draw.rect(screen, (150, 30, 30, 200), self.pass_button_rect, width=3, border_radius=10)
            pass_text = fonts['medium'].render("不出", True, WHITE)
            screen.blit(pass_text, (self.pass_button_rect.centerx - pass_text.get_width() // 2, 
                                        self.pass_button_rect.centery - pass_text.get_height() // 2))
            
            # 出牌按钮
            self.play_button_rect = pygame.Rect(
                SCREEN_WIDTH - button_width * 2 - button_margin * 2,
                SCREEN_HEIGHT - button_height - button_margin,
                button_width,
                button_height
            )
            pygame.draw.rect(screen, (50, 150, 50, 200), self.play_button_rect, border_radius=10)
            pygame.draw.rect(screen, (30, 100, 30, 200), self.play_button_rect, width=3, border_radius=10)
            play_text = fonts['medium'].render("出牌", True, WHITE)
            screen.blit(play_text, (self.play_button_rect.centerx - play_text.get_width() // 2, 
                                        self.play_button_rect.centery - play_text.get_height() // 2))
        
        pygame.display.update()

# 主游戏循环
def main():
    game = GuandanGame()
    game.deal_cards()
    
    clock = pygame.time.Clock()
    running = True
    current_player = 0 # 游戏进程回合
    
    while running:
        game.draw_game(current_player) # 初始绘制游戏界面
        if current_player == 0:
            # 玩家回合
            for event in pygame.event.get():
                # 始终get用户的操作
                if event.type == pygame.QUIT:
                    running = False
                    
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    mouse_x, mouse_y = pygame.mouse.get_pos()
                    # 先检测按钮点击
                    button_clicked = game.get_button_at_position(mouse_x, mouse_y)
                    if button_clicked:
                        if button_clicked == 'play':
                            # 处理出牌逻辑
                            game.current_cards = [card for card in game.players[0].hand if card.selected]
                            if not game.check_cards():
                                # 出牌逻辑不合法，重置
                                reset_text = fonts['medium'].render("出牌逻辑不合法，请重新选择", True, RED)
                                screen.blit(reset_text, (SCREEN_WIDTH // 2 - reset_text.get_width() // 2, SCREEN_HEIGHT - 300 - 100))
                                pygame.display.flip()
                                pygame.time.delay(1000)
                                for card in game.players[0].hand:
                                    card.selected = False
                            else:
                                # TODO: 画上出牌内容
                                #pygame.display.flip()
                                game.players[0].hand = [card for card in game.players[0].hand if not card.selected]
                                game.players[0].hand_groups = {} # 重置
                                current_player = (current_player + 1) % 4
                        elif button_clicked == 'pass':
                            # 处理不出逻辑
                            refuse_text = fonts['medium'].render("不出", True, BLACK)
                            screen.blit(refuse_text, (SCREEN_WIDTH // 2 - refuse_text.get_width() // 2, SCREEN_HEIGHT - 300 - 100))
                            pygame.display.flip()
                            pygame.time.delay(1000)
                            for card in game.players[0].hand:
                                card.selected = False
                            game.current_cards = []
                            current_player = (current_player + 1) % 4
                    else:
                        # 如果没有点击按钮，再检测牌的选择
                        clicked_card = game.get_card_at_position(mouse_x, mouse_y)
                        if clicked_card:
                            clicked_card.selected = not clicked_card.selected

        else:
            # 机器人回合
            #player = game.players[rounds % 4]
            current_player = (current_player + 1) % 4

        clock.tick(30)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()