
import random
import curses

#init screen by curses library
screan = curses.initscr()
#hide the cursor
curses.curs_set(0)
#create screan height and width by getmaxyx()//this function return of height and width
screan_height, screan_width = screan.getmaxyx()
#create window by newwin()
window = curses.newwin(screan_height, screan_width, 0, 0)#0 ,0 is start point of window
#init window to take input
window.keypad(1)
#set delay time for update
window.timeout(130)
#set snake head position
Snak_x=screan_width//4
Snake_y=screan_height//2
#define snake body position
Snake=[
    [Snake_y,Snak_x],
    [Snake_y,Snak_x-1],
    [Snake_y,Snak_x-2]
]
#create food in middle screan
food = [screan_height//2,screan_width//2]
#add food as symbol PI
window.addch(food[0],food[1],curses.ACS_PI)#take 3 argument symbol and position
#set initial direction
key=curses.KEY_RIGHT
#create game loop
while True:
  #get next key from user
  next_key=window.getch()
  #check if user enter key or not
  key=key if next_key==-1 else next_key
  #check if snake hit the wall or itself or not
  if Snake[0][0] in [0,screan_height -1] or Snake[0][1] in [0,screan_width -1] or Snake[0] in Snake[1:]:
    curses.endwin()
    quit()#exit from game
    # set new head position
  new_head=[Snake[0][0],Snake[0][1]]
  #check direction
  if key==curses.KEY_DOWN:
    new_head[0]+=1
  if key==curses.KEY_UP:
    new_head[0]-=1
  if key==curses.KEY_LEFT:
    new_head[1]-=1
  if key==curses.KEY_RIGHT:
    new_head[1]+=1

#insert new head to snake
  Snake.insert(0,new_head)
  #check if snake eat food or not
  if Snake[0]==food:
    #create new food
    food=None
    while food is None:
      new_food=[
        random.randint(1,screan_height-2),
        random.randint(1,screan_width-2)
      ]
      food=new_food if new_food not in Snake else None
    window.addch(food[0],food[1],curses.ACS_PI)
  else:
    #remove tail of snake
  
    tail = Snake.pop()

  
    if 0 <= tail[0] < screan_height and 0 <= tail[1] < screan_width:
        window.addch(tail[0], tail[1], ' ')

   
    if 0 <= Snake[0][0] < screan_height and 0 <= Snake[0][1] < screan_width:
        window.addch(Snake[0][0], Snake[0][1], curses.ACS_CKBOARD)

