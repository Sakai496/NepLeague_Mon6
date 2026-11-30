import pygame as pg, sys
pg.init()
screen = pg.display.set_mode((800, 600))

# 2.この下をずっとループする
while True:

    # 3. 画面を初期化する
    screen.fill(pg.Color("WHITE"))

    

    # 6.画面を更新する
    pg.display.update()

    # スクリプト基準で安全にPNGを読み込み（透過対応）
img_path = Path(__file__).parent / "images" / "e_olld-jp.png"
player_img = pygame.image.load(str(img_path)).convert_alpha()

# 配置座標（左上基準）
x, y = 100, 150

running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

  screen.fill((30, 30, 30))
  screen.blit(player_img, (x, y))  # 指定座標に配置
  pygame.display.flip()
  clock.tick(60)

pygame.quit()