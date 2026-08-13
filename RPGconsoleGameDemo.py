#the RPG demo console game

#a project by DANI

#programming by Danyal Hatami
import numpy as np
import os


#Wall
wl="#"

#FreeWayRoad
fw=" "

#Player
pl="&"

#DeadPlayerCorpse
dpc="@"

#Enemy
en="$"

#PlayerPositionX
px=1

#PlayerPositionY
py=1

#PlayerhealthBar
hp=3

#PlayerHealthIcon
hpic=" +*+ "

#UpKeyboardButton
kbu="w"

#DownKeyboardButton
kbd="s"

#LeftKeyboardButton
kbl="a"

#RightKeyboardButton
kbr="d"





#you can customize the game map by adding and placing tilemap varibles
#also you can change the size of map by adding [], on down of rows and adding varibles with ,togather
# free way road tile: fw
# wall tile: wl
#
#
#
#
# another tiles and maps will publish soon
map=np.array((
[wl,wl,wl,wl,wl,wl,wl,wl],
[wl,pl,fw,fw,fw,fw,fw,wl],
[wl,fw,fw,fw,fw,fw,fw,wl],
[wl,fw,fw,fw,fw,fw,fw,wl],
[wl,fw,fw,fw,fw,fw,fw,wl],
[wl,fw,fw,fw,fw,fw,fw,wl],
[wl,fw,fw,fw,fw,fw,fw,wl],
[wl,fw,fw,fw,fw,fw,fw,wl],
[wl,fw,fw,fw,fw,fw,fw,wl],
[wl,fw,fw,fw,fw,fw,fw,wl],
[wl,fw,fw,fw,fw,fw,fw,wl],
[wl,fw,fw,fw,fw,fw,fw,wl],
[wl,wl,wl,wl,wl,wl,wl,wl]))


txt=""
def show() :
	global txt
	print("HP:", hpic * hp)
	if hp==0 or hp<0 :
		print("×××××")
	
	print("__________________")
	print("")
	for row in map:
		print(' '.join(row))
    
	print("")
	print("==================")
	print("COMMANDS :")
	print("")
	print("go Up :",kbu)
	print("go Down :",kbd)
	print("go Left:",kbl)
	print("go Right:",kbr)
	print("!Suicide!:qpzm")
	print("")
	
	txt=input("write your move :::")
	
	
while 1 :
	if hp<=0 :
		map[py][px]=dpc
		print("YOU LOSE THE GAME")
		print("YOU'RE DEAD NOW !")
	show()
	if hp>0 and (txt==kbd) and (map[py+1][px]==fw) :
		map[py][px]=fw
		py=py+1
		map[py][px]=pl
		
	if hp>0 and (txt==kbu) and (map[py-1][px]==fw) :
		map[py][px]=fw
		py=py-1
		map[py][px]=pl
		
	if hp>0 and (txt==kbr) and (map[py][px+1]==fw) :
		map[py][px]=fw
		px=px+1
		map[py][px]=pl
	if txt=="qpzm" :
		hp=0
		
	if hp>0 and (txt==kbl) and (map[py][px-1]==fw) :
		map[py][px]=fw
		px=px-1
		map[py][px]=pl
	os.system('clear')
	
	
		