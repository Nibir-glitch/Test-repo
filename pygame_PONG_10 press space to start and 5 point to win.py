import pygame
pygame.init()

size=(700,500)
screen=pygame.display.set_mode(size)
pygame.display.set_caption("PONG")

#Defining colors:
black=(0,0,0)
white=(255,255,255)



#Defining paddle position as variable in y axis bcz y axis er ordinate change hobe
paddle1_y=200
paddle2_y=200

#Define player velocity:
paddle1_vel=0
paddle2_vel=0

#Initial position of the ball
ball_x=350
ball_y=250

#Define velocity of ball:
ball_vel_x=6
ball_vel_y=6

#Defining initial score
score1=0
score2=0

#Defining font:
font=pygame.font.Font(pygame.font.get_default_font(),50)           

#Control speed or refresh rate or fps:
clock=pygame.time.Clock() 

#Press Space to start er code
show_start_screen =  True
win_score=5
won_by=0  #Eikhane 0 mane game continue hocche, 1 means player 1 wins and 2 means player 2 wins

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
        #paddle 1
        elif event.type==pygame.KEYDOWN:
            if event.key==pygame.K_w:
                paddle1_vel=-8
            if event.key==pygame.K_s:
                paddle1_vel=8
        #paddle 2
            elif event.key==pygame.K_UP:
                paddle2_vel=-8
            elif event.key==pygame.K_DOWN:
                paddle2_vel=8
            if event.key==pygame.K_SPACE:          #Space press korle show start screen false
                show_start_screen= False
                if won_by!=0:                         #And jodi won_by 0 na thake , that is kono player jite jay, taile space press korle abar game restart nibe or won_by 0 hoyr jabe...
                    won_by=0
        elif event.type==pygame.KEYUP:
            #paddle 1
            if event.key==pygame.K_w or event.key==pygame.K_s:
                paddle1_vel=0
            #Paddle 2    
            elif event.key==pygame.K_UP or event.key==pygame.K_DOWN:
                paddle2_vel=0
    #Game logic:
    screen.fill(black)
    if show_start_screen:
        initial_text= "Press SPACE to start"
        #if won_by==1:
         #   initial_text="Player 1 WINS!!!"             #won_by 1 hoile player 1 jitse so tokhon eita show korbe
        #elif won_by==2:
         #   initial_text="Player 2 WINS!!!"
         #Ei same jinishkei ekhon arektu smartly lekhbo
        if won_by!=0:
            initial_text=f"Player {won_by} wins!!!"      #Eitar mane, jodi won_by 0 na hoy then initial text hobe eita. Here f means formatted etxt or string, eita diye string e variable dhukate pari jeita logic onujayi oi value put kore print hobe.
        text=font.render(initial_text, 1, white)
        screen.blit(text, (100,150))
    if not show_start_screen:            #Jodi start screen show na kore tailei logic ta run hobe that is game ta run hobe.
        if 0<= paddle1_y + paddle1_vel <=400:            
            paddle1_y= paddle1_y + paddle1_vel
        if 0<= paddle2_y + paddle2_vel <=400:    
            paddle2_y=paddle2_y+paddle2_vel
        #Ball bounce logic
        #if 0<= ball_x + ball_vel_x <= 700:                      
        #   ball_x += ball_vel_x 
        #else:
        #   ball_vel_x *= -1               

        #if 0<= ball_y + ball_vel_y <= 500:                 
        #   ball_y += ball_vel_y
        #else:
        #   ball_vel_y *= -1
        
        #Amra ei logic takei abar notun kore lekhbo

        ball_x += ball_vel_x
        ball_y += ball_vel_y

        #if ball_x< 0 or ball_x>700:         
            #ball_vel_x *= -1
        if ball_y<0 or ball_y>500:
            ball_vel_y *= -1
        if ball_x<0:                     
            score2 +=1
            ball_x=350
            ball_y=250
            paddle1_x=0
            paddle1_y=200
            paddle2_x=690
            paddle2_y=200
            show_start_screen=True            #Player 1 score korle start sreen true kore disi
            if score2>=win_score:               #Player 2 er score win_score er shoman hoile won_by=2 hoye jabe and start screen show korbe jar logic upore disi.
                won_by=2
                show_start_screen=True 
                score2=0
                score1=0      
        if ball_x>700:
            score1 +=1
            ball_x=350
            ball_y=250
            paddle1_x=0
            paddle1_y=200
            paddle2_x=690
            paddle2_y=200
            show_start_screen=True
            if score1>=win_score:
                won_by=1
                show_start_screen=True
                score2=0
                score1=0 
    #Reflect mechanism:
    if paddle1_y<= ball_y<=paddle1_y+100 and ball_x<15 and ball_vel_x<0:      
        ball_vel_x *= -1
    if paddle2_y<= ball_y <= paddle2_y+100 and ball_x>685 and ball_vel_x>0:
        ball_vel_x *= -1
    clock.tick(60)                       
    
    
    pygame.draw.rect(screen,white,[0,paddle1_y,10,100])
    pygame.draw.rect(screen,white,[690,paddle2_y,10,100])
    pygame.draw.line(screen, white, [350,0],[350,500],3)
    pygame.draw.circle(screen,white,[ball_x,ball_y],10)

    #Draw scores:
    text1=font.render(str(score1), 1, white)  
    text2=font.render(str(score2), 1, white)

    screen.blit(text1, (250,10))      
    screen.blit(text2, (420,10))       

    pygame.display.update()

    