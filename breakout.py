"""
打砖块小游戏 - Breakout
控制挡板反弹小球，击碎所有砖块即可获胜！
"""

import pygame
import sys
import random

# 初始化 Pygame
pygame.init()

# 常量设置
WIDTH, HEIGHT = 600, 400
FPS = 60

# 颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 50, 50)
GREEN = (50, 255, 50)
BLUE = (50, 50, 255)
YELLOW = (255, 255, 50)
COLORS = [RED, GREEN, BLUE, YELLOW]

# 游戏元素尺寸
PADDLE_W, PADDLE_H = 100, 15
BALL_SIZE = 10
BRICK_W, BRICK_H = 54, 20

# 创建窗口
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("打砖块")
clock = pygame.time.Clock()
font = pygame.font.SysFont("simsun", 30)


def reset_game():
    """重置游戏状态"""
    # 挡板
    paddle = pygame.Rect(WIDTH // 2 - PADDLE_W // 2, HEIGHT - 40, PADDLE_W, PADDLE_H)
    # 小球
    ball = pygame.Rect(WIDTH // 2, HEIGHT // 2, BALL_SIZE, BALL_SIZE)
    # 球的速度
    ball_speed = [random.choice([-4, 4]), -4]
    # 砖块
    bricks = []
    for row in range(5):
        for col in range(WIDTH // (BRICK_W + 3)):
            brick = pygame.Rect(col * (BRICK_W + 3) + 3, row * (BRICK_H + 3) + 30,
                                BRICK_W, BRICK_H)
            bricks.append(brick)
    return paddle, ball, ball_speed, bricks, 0, False


def main():
    paddle, ball, ball_speed, bricks, score, game_over = reset_game()
    running = True

    while running:
        # 事件处理
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and game_over:
                    paddle, ball, ball_speed, bricks, score, game_over = reset_game()
                if event.key == pygame.K_r and game_over:
                    paddle, ball, ball_speed, bricks, score, game_over = reset_game()

        if not game_over:
            # 挡板移动
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and paddle.left > 0:
                paddle.x -= 6
            if keys[pygame.K_RIGHT] and paddle.right < WIDTH:
                paddle.x += 6

            # 球移动
            ball.x += ball_speed[0]
            ball.y += ball_speed[1]

            # 墙壁碰撞
            if ball.left <= 0 or ball.right >= WIDTH:
                ball_speed[0] = -ball_speed[0]
            if ball.top <= 0:
                ball_speed[1] = -ball_speed[1]
            # 底部掉落 = 游戏结束
            if ball.bottom >= HEIGHT:
                game_over = True

            # 挡板碰撞
            if ball.colliderect(paddle) and ball_speed[1] > 0:
                ball_speed[1] = -ball_speed[1]
                # 让球碰到挡板不同位置有不同角度
                offset = (ball.centerx - paddle.centerx) / (PADDLE_W // 2)
                ball_speed[0] = int(offset * 5)

            # 砖块碰撞
            hit_index = ball.collidelist(bricks)
            if hit_index != -1:
                # 判断从哪个方向撞到砖块
                brick = bricks[hit_index]
                if abs(ball.bottom - brick.top) < 5 or abs(ball.top - brick.bottom) < 5:
                    ball_speed[1] = -ball_speed[1]
                else:
                    ball_speed[0] = -ball_speed[0]
                bricks.pop(hit_index)
                score += 10

            # 胜出检测
            if len(bricks) == 0:
                game_over = True

        # 绘制
        screen.fill(BLACK)
        # 挡板
        pygame.draw.rect(screen, WHITE, paddle)
        # 小球
        pygame.draw.ellipse(screen, WHITE, ball)
        # 砖块
        for i, brick in enumerate(bricks):
            pygame.draw.rect(screen, COLORS[i % len(COLORS)], brick)
            pygame.draw.rect(screen, BLACK, brick, 1)  # 边框
        # 分数
        score_text = font.render(f"分数: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        # 游戏结束/胜利信息
        if game_over:
            if len(bricks) == 0:
                msg = font.render("恭喜通关！按 R 或空格 重新开始", True, GREEN)
            else:
                msg = font.render("游戏结束！按 R 或空格 重新开始", True, RED)
            screen.blit(msg, (WIDTH // 2 - msg.get_width() // 2, HEIGHT // 2))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
