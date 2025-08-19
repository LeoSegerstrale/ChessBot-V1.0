#Hello! If you are looking at this its a bit weird but okay. Here is my Chessbot LeoFish, its horrendously written but it works :D.
#Its not great but it actually evaluates moves and plays the best one :)
#I did not use AI to make this, my proof is the horrendously written code that no semi competent programmer would ever write
#Works on algebraic Chess notation so if u dont know what it is, look it up, glhf!


import copy
import random
#import time


finished = False


PAWN_VALUE = 10
KNIGHT_VALUE = 30
BISHOP_VALUE = 30
ROOK_VALUE  = 50
QUEEN_VALUE = 90
KING_VALUE = 1000
NUMBEROFMOVESDEPTH2 = -5


SPACE = ""


Chessboard = [[" ","a","b","c","d","e","f","g","h"],
              ["8"," "," "," "," "," "," "," "," ",],
              ["7"," "," "," "," "," "," "," "," ",],
              ["6"," "," "," "," "," "," "," "," ",],
              ["5"," "," "," "," "," "," "," "," ",],
              ["4"," "," "," "," "," "," "," "," ",],
              ["3"," "," "," "," "," "," "," "," ",],
              ["2"," "," "," "," "," "," "," "," ",],
              ["1"," "," "," "," "," "," "," "," ",],
             ]






def setupChessboard(Chessboard):
    typeChess = input("Normal Chess or Fischer Random: ")
    typeChess = typeChess.lower()
    BpawnWall = ["7","Bpawn","Bpawn","Bpawn","Bpawn","Bpawn","Bpawn","Bpawn","Bpawn"]
    ogBbackRank = ["8","Brook","Bknight","Bbishop","Bqueen","Bking","Bbishop","Bknight","Brook"]
    WpawnWall = ["2","Wpawn","Wpawn","Wpawn","Wpawn","Wpawn","Wpawn","Wpawn","Wpawn"]
    ogWbackRank = ["1","Wrook","Wknight","Wbishop","Wqueen","Wking","Wbishop","Wknight","Wrook"]
    Chessboard[2] = BpawnWall
    Chessboard[-2] = WpawnWall
    if "normal" in typeChess:
        Chessboard[1] = ogBbackRank
        Chessboard[-1] = ogWbackRank
    else:
        newBbackRank = []
        newWbackRank = []
        newWbackRank.append(ogWbackRank[0])
        ogWbackRank = ogWbackRank[1:]
        newBbackRank.append(ogBbackRank[0])
        ogBbackRank = ogBbackRank[1:]


        for count in range(len(ogWbackRank)):
            num = random.randint(0,len(ogWbackRank)-1)
            newBbackRank.append(ogBbackRank[num])
            del ogBbackRank[num]
            newWbackRank.append(ogWbackRank[num])
            del ogWbackRank[num]
        Chessboard[1] = newBbackRank
        Chessboard[-1] = newWbackRank
           
    return Chessboard


def whiteOrBlack():
    choice = input("do you wanna play as white or black: ")
    if choice.lower() == "white":
        return "white"
    else:
        return "black"
   
def notationSwitch(piece):
    piece = piece.lower()
    if piece[0] == "r":
        return "rook"
    elif piece[0] == "n":
        return "knight"
    elif piece[0] == "b":
        return "bishop"
    elif piece[0] == "q":
        return "queen"
    elif piece[0] == "k":
        return "king"


def listoMoves(move,append):
    moveList = []
    if append == True:
        moveList.append(move)
    return moveList


def userMove(Chessboard,colour):
    piecemove = []
    extraInfo = ""
    capture = False
    move = input("please enter in your move: ")
    if move.lower() == "end":
        return ""
    listoMoves(move,True)
    move = move.replace("#","")
    move = move.replace("+","")


    if move[0] in Chessboard[0][1:]:
        piecemove.append("pawn")
        piecemove.append(move)
       
    elif "0-0" in move.upper():
        piecemove.append("castle")
        piecemove.append(move)


    else:
        piecemove.append(move[:-2])
        piecemove.append(move[-2:])


    piece = piecemove[0]


    if piece != "pawn" and piece != "castle":
        if "x" in move:
            move = move.replace("x","")
            capture = True
        if len (move) == 4:
            extraInfo = move[1]
            move = move[0]+move[2:]
        elif len (move) == 5:
            extraInfo = str(move[1]) + str(move[2])
            move = move[0]+move[3:]
        move = move[1:]
        piece = notationSwitch(piece)


    elif piece == "pawn":
        if "x" in move:
            move = move.replace("x","")
            capture = True
        if "=" in move:
            extraInfo = str(move[-2:])
            move = move[:-2]


        if len (move) == 3:
            extraInfo = extraInfo + move[0]
            move = str(move[1:])


    piece = colour[0].upper() + piece
    Chessboard = findUserMove(Chessboard,piece,move,extraInfo,capture)


    return Chessboard


def findUserMove(Chessboard,piece,move,extraInfo,capture):


    normalMove = True
    count = 0


    if "castle" not in piece:


        pieceLocation = findPiece(Chessboard,move)
        move = str(pieceLocation[1])+str(pieceLocation[0])
        count = pieceLocation[1]


    if "pawn" in piece:
        potentialMoves = pawnMover(Chessboard, piece,move,count)
    elif "knight" in piece:
        potentialMoves = knightMover(move)
    elif "bishop" in piece:
        potentialMoves = bishopMover(Chessboard,piece, move)
    elif "rook" in piece:
        potentialMoves = rookMover(Chessboard,piece, move)
    elif "queen" in piece:
        potentialMoves = queenMover(Chessboard,piece, move)
    elif "king" in piece:
        potentialMoves = kingMover(Chessboard,piece, move, False)
    elif "castle" in piece:
        Chessboard = castle(Chessboard, piece, move)  
        normalMove = False


             
    if normalMove == True:


        if "pawn" in piece and "=" in extraInfo:


            colour = piece[0]
            newpiece = extraInfo[1]


            if len(extraInfo)>2:              
                extraInfo = extraInfo[2:]
            else:
                extraInfo = ""
            Chessboard = playerOriginDeleter(Chessboard,piece,potentialMoves,extraInfo)
           
            piece = notationSwitch(newpiece)
            piece = colour + piece
        else:
            ogMove = move
            Chessboard = playerOriginDeleter(Chessboard,piece,potentialMoves,extraInfo,ogMove,capture)


        Chessboard[pieceLocation[1]][pieceLocation[0]] = piece
    return Chessboard


def isMoveInBound(move):
    if 1 <= move[0] <= 8 and 1 <= move[1] <= 8:
        return "valid"
    else:
        return "invalid"


def pawnMover(Chessboard, piece, move, count):


    possibleMoves = []


    count = move[1]
    count = int(count)




    if piece[0].lower() == "w":




        if piece in Chessboard[int(move[0])+1][count]:
            possibleMoves.append([int(move[0])+1,count])


        elif piece in Chessboard[int(move[0])+2][count] and Chessboard[int(move[0])+2][0] == "2":
            possibleMoves.append([int(move[0])+2,count])
       
        if (Chessboard[int(move[0])][count] != " " and "W" not in Chessboard[int(move[0])][count]) or Chessboard[int(move[0])][0] == "6":
            possibleMoves.append([int(move[0])+1,count+1])
            possibleMoves.append([int(move[0])+1,count-1])
       
    else:


        if piece in Chessboard[int(move[0])-1][count]:
            possibleMoves.append([int(move[0])-1,count])


        elif piece in Chessboard[int(move[0])-2][count] and Chessboard[int(move[0])-2][0] == "7":
            possibleMoves.append([int(move[0])-2,count])


        if (Chessboard[int(move[0])][count] != " " and "B" not in Chessboard[int(move[0])][count]) or Chessboard[int(move[0])][0] == "3":
            possibleMoves.append([int(move[0])-1,count+1])
            possibleMoves.append([int(move[0])-1,count-1])


       
    return possibleMoves


def rookMover(Chessboard, piece, location):


    potentialMoves = []
    count = 0


    Dow = [1,0]
    Up = [-1,0]
    Left = [0,-1]
    right = [0,1]


    possibleDirections = [Dow,Up,Left,right]


    for direction in possibleDirections:
        moveY = int(direction[0])
        moveX = int(direction[1])


        count = 1
        validMove = True
       
        while 1 <= int(location[1]) + moveX * count <= 8 and 1 <= int(location[0]) + moveY * count <= 8 and validMove == True:


            move = [int(location[0]) + moveY * count, int(location[1]) + moveX * count]


            if piece == Chessboard[move[0]][move[1]]:
                potentialMoves.append(move)
 
            elif piece[0] in Chessboard[move[0]][move[1]]:
                validMove = False
               
            elif piece[0] not in Chessboard[move[0]][move[1]] and Chessboard[move[0]][move[1]] != " ":
                validMove = False
                potentialMoves.append(move)
               
            else:
                potentialMoves.append(move)


            count = count+1
    return potentialMoves


def knightMover(location):
    potentialMoves = []
    yCoord = int(location[0])
    xCoord = int(location[1])


    move = [yCoord + 2, xCoord+1]
    if isMoveInBound(move) == "valid":
        potentialMoves.append(move)
       
    move = [yCoord+ 2, xCoord-1]
    if isMoveInBound(move) == "valid":
        potentialMoves.append(move)


    move = [yCoord - 2, xCoord+1]
    if isMoveInBound(move) == "valid":
        potentialMoves.append(move)


    move = [yCoord - 2, xCoord-1]
    if isMoveInBound(move) == "valid":
        potentialMoves.append(move)
   
    move = [yCoord + 1, xCoord+2]
    if isMoveInBound(move) == "valid":
        potentialMoves.append(move)


    move = [yCoord + 1, xCoord-2]
    if isMoveInBound(move) == "valid":
        potentialMoves.append(move)


    move = [yCoord - 1, xCoord+2]
    if isMoveInBound(move) == "valid":
        potentialMoves.append(move)


    move = [yCoord - 1, xCoord-2]
    if isMoveInBound(move) == "valid":
        potentialMoves.append(move)


    return potentialMoves


def bishopMover(Chessboard,piece, location):


    potentialMoves = []
    count = 0
    diagRightDow = [1,1]
    diagRightUp = [-1,1]
    diagLeftDow = [1,-1]
    diagLeftUp = [-1,-1]
    possibleDirections = [diagRightDow,diagRightUp,diagLeftDow,diagLeftUp]


    for direction in possibleDirections:
        moveY = int(direction[0])
        moveX = int(direction[1])


        count = 1
        validMove = True


        while 1 <= int(location[1]) + moveX * count <= 8 and 1 <= int(location[0]) + moveY * count <= 8 and validMove == True:


            move = [int(location[0]) + moveY * count, int(location[1]) + moveX * count]


            if piece == Chessboard[move[0]][move[1]]:
                potentialMoves.append(move)
 
            elif piece[0] in Chessboard[move[0]][move[1]]:
                validMove = False
       
            elif piece[0] not in Chessboard[move[0]][move[1]] and Chessboard[move[0]][move[1]] != " ":
                validMove = False
                potentialMoves.append(move)
   
            else:
                potentialMoves.append(move)


            count = count+1
    return potentialMoves


def queenMover(Chessboard,piece, location):


    possibleMoves = bishopMover(Chessboard,piece, location)
    additionalMoves = rookMover(Chessboard,piece, location)


    for move in additionalMoves:
        possibleMoves.append(move)


    return possibleMoves


def kingMover(Chessboard,piece, location, botmove):


    kingmove = False
    done = True
    potentialMoves = []
    diagRightDow = [1,1]
    diagRightUp = [-1,1]
    diagLeftDow = [1,-1]
    diagLeftUp = [-1,-1]
    down = [1,0]
    up = [-1,0]
    left = [0,-1]
    right = [0,1]


    possibleDirections = [ diagRightDow, diagRightUp,diagLeftDow,diagLeftUp,right, left, up, down ]
   
    for direction in possibleDirections:
        moveY = int(direction[0])
        moveX = int(direction[1])
       
        move = [int(location[0]) + moveY, int(location[1]) + moveX]


        if move[0] > 8  or move[0] < 1 or move[1] > 8 or move[1] < 1:
            pass


        elif piece == Chessboard[move[0]][move[1]]:
            potentialMoves.append(move)
 
        elif piece[0] in Chessboard[move[0]][move[1]]:
            validMove = False
               
        elif piece[0] not in Chessboard[move[0]][move[1]] and Chessboard[move[0]][move[1]] != " ":
            potentialMoves.append(move)


        else:
            potentialMoves.append(move)
    if botmove == True:
        if piece[0] == "W":
            prevMove = listoMoves("",False)
            for move in prevMove[::2]:
                if "K" in move.upper():
                    kingmove = True
                    break
                else:
                    pass
            if "king" in Chessboard[8][5]:
                if kingmove == False:
                    if Chessboard[8][1] == "Wrook":
                        for space in Chessboard[8][2:]:
                            if piece == space:
                                move = "0-0-0"
                                potentialMoves.append(move)
                                break
                            elif piece != " ":
                                break
                    if Chessboard[8][8] == "Wrook":
                        for space in Chessboard[8][:-1][::-1]:
                            if piece == space:
                                move = "0-0"
                                potentialMoves.append(move)
                                break
                            elif piece != " ":
                                break
        else:
            prevMove = listoMoves("",False)
            for move in prevMove[::2]:
                if "K" in move.upper():
                    kingmove = True
                    break
                else:
                    pass
            if "king" in Chessboard[1][5]:
                if kingmove == False:
                    if Chessboard[1][1] == "Wrook":
                        for space in Chessboard[1][1:]:
                            if piece == space:
                                move = "0-0-0"
                                potentialMoves.append(move)
                                break
                            elif piece != " ":
                                break
                    if Chessboard[1][8] == "Wrook":
                        for space in Chessboard[1][:-1][::-1]:
                            if piece == space:
                                move = "0-0"
                                potentialMoves.append(move)
                                break
                            elif piece != " ":
                                break
           


    return potentialMoves


def castle(Chessboard, piece, move):




    colour = piece[0]
   


    if len(move) == 3:
        if colour == "W":
            Chessboard[8][5] = " "
            Chessboard[8][7] = "Wking"
            Chessboard[8][8] = " "
            Chessboard[8][6] = "Wrook"
           
        else:
            Chessboard[1][5] = " "
            Chessboard[1][7] = "Bking"
            Chessboard[1][8] = " "
            Chessboard[1][6] = "Brook"
    else:
        if colour == "W":
            Chessboard[8][5] = " "
            Chessboard[8][3] = "Wking"
            Chessboard[8][1] = " "
            Chessboard[8][4] = "Wrook"
       
        else:
            Chessboard[1][5] = " "
            Chessboard[1][3] = "Bking"
            Chessboard[1][1] = " "
            Chessboard[1][4] = "Brook"


    return Chessboard
           
def playerOriginDeleter(Chessboard, piece, moves, extraInfo,ogMove,capture):


    for move in moves:


        yCoord = int(move[0])
        xCoord = int(move[1])


        if piece == Chessboard[yCoord][xCoord] and (extraInfo == "" or extraInfo == Chessboard[0][xCoord] or extraInfo == Chessboard[yCoord][0] or extraInfo == (str(Chessboard[0][xCoord]) + str(Chessboard[yCoord][0]))):
            Chessboard[yCoord][xCoord] = " "


            if "pawn" in piece and capture == True and (piece[0] == "W" and Chessboard[yCoord][0] == "5") or (piece[0] == "B" and Chessboard[yCoord][0] == "4"):


                if piece[0] == "W":
                    if Chessboard[int(ogMove[0])][int(ogMove[1])] == " ":
                        Chessboard[int(ogMove[0])+1][int(ogMove[1])] = " "
                if piece[0] == "B":
                    if Chessboard[int(ogMove[0])][int(ogMove[1])] == " ":
                        Chessboard[int(ogMove[0])-1][int(ogMove[1])] = " "


            return Chessboard


def findPiece (Chessboard, move):
    count = 0
    count2 = 0
    for column in Chessboard[0]:
            if column == move[0]:


                break
            count = count + 1
    for row in Chessboard:
        if row[0] == move[1]:
            break
        count2 = count2 + 1
    coordinates = [count,count2]


    return coordinates
   


    #piece = str(colour[0) + piece


    #piecemove[0] = piece


   


    #location = findPiece(Chessboard, piece)


    #return Chessboard


def pieceListLocationFinder(Chessboard,colour):
    pieceList= []
    colour = colour[0].upper()
    xAxisLoc = 0
    yAxisLoc = 0


    for rank in Chessboard:
        xAxisLoc = 0
        for space in rank:
            if colour in space:
                pieceInfo = [space,str(yAxisLoc) + str(xAxisLoc)]
                pieceList.append(pieceInfo)
            xAxisLoc = xAxisLoc + 1
        yAxisLoc = yAxisLoc + 1
    return pieceList


def kingChecker(Chessboard,colour):
   
    colour = colour[0].upper()
    xAxisLoc = 0
    yAxisLoc = 0
    piece = colour+"king"


    for rank in Chessboard:
        for space in rank:
            if piece in space:
                return True
            xAxisLoc = xAxisLoc + 1
        yAxisLoc = yAxisLoc + 1
    return False


def botMovePlacerAndDeleter(Chessboard, piece, destination, origin):




    if len (destination) == 3:
        Chessboard[int(origin[0])][int(origin[1])] = " "
        piece = destination[2]
        Chessboard[int(destination[0])][int(destination[1])] = piece




    elif "pawn" in piece and Chessboard[int(destination[0])][int(destination[1])] == " ":
        Chessboard[int(origin[0])][int(origin[1])] = " "
        Chessboard[int(destination[0])][int(destination[1])] = piece
       
    else:
        Chessboard[int(origin[0])][int(origin[1])] = " "
        Chessboard[int(destination[0])][int(destination[1])] = piece


    return Chessboard


def botPawnMove(Chessboard, piece, location):


    possiblePromotions = ["queen","knight","bishop","rook"]


    possibleMoves = []
   
    if piece[0].lower() == "w":


        if Chessboard[int(location[0]) - 1][int(location[1])] == " ":
           
            possibleMoves.append([int(location[0])-1,int(location[1])])
            if Chessboard[int(location[0])-1][0] == "8":
                for promotion in possiblePromotions:
                    promotion = piece[0].upper()+promotion
                    possibleMoves.append([int(location[0])-1,int(location[1]),promotion])


               
            if Chessboard[int(location[0])][0] == "2" and Chessboard[int(location[0]) - 2][int(location[1])] == " ":
                possibleMoves.append([int(location[0])-2,location[1]])
        if location[1]!= "1":
            if piece[0] not in Chessboard[int(location[0]) - 1][int(location[1]) - 1] and Chessboard[int(location[0]) - 1][int(location[1]) - 1] != " ":
                if Chessboard[int(location[0])-1][0] == "8":
                    for promotion in possiblePromotions:
                        promotion = piece[0].upper()+promotion
                        possibleMoves.append([int(location[0])-1,int(location[1]) - 1,promotion])
                else:
                    possibleMoves.append([int(location[0])-1,int(location[1])-1])
        if location[1] != "8":
            if piece[0] not in Chessboard[int(location[0]) - 1][int(location[1]) + 1] and Chessboard[int(location[0]) - 1][int(location[1]) + 1] != " ":
                possibleMoves.append([int(location[0])-1,int(location[1])+1])    
                if Chessboard[int(location[0])-1][0] == "8":
                    for promotion in possiblePromotions:
                        promotion = piece[0].upper()+promotion
                        possibleMoves.append([int(location[0])-1,int(location[1]) + 1,promotion])
                else:
                    possibleMoves.append([int(location[0])-1,int(location[1])+1])
    else:


        if Chessboard[int(location[0]) + 1][int(location[1])] == " ":
           
            possibleMoves.append([int(location[0])+1,int(location[1])])
            if Chessboard[int(location[0])+1][0] == "1":
                for promotion in possiblePromotions:
                    promotion = piece[0].upper()+promotion
                    possibleMoves.append([int(location[0])+1,int(location[1]),promotion])


               
            if Chessboard[int(location[0])][0] == "7" and Chessboard[int(location[0]) + 2][int(location[1])] == " ":
                possibleMoves.append([int(location[0])+2,location[1]])
        if location[1]!= "1":
            if piece[0] not in Chessboard[int(location[0]) + 1][int(location[1]) - 1] and Chessboard[int(location[0]) + 1][int(location[1]) - 1] != " ":
                if Chessboard[int(location[0])+1][0] == "1":
                    for promotion in possiblePromotions:
                        promotion = piece[0].upper()+promotion
                        possibleMoves.append([int(location[0])+1,int(location[1]) - 1,promotion])
                else:
                    possibleMoves.append([int(location[0])+1,int(location[1])-1])
        if location[1] != "8":
            if piece[0] not in Chessboard[int(location[0]) + 1][int(location[1]) + 1] and Chessboard[int(location[0]) + 1][int(location[1]) + 1] != " ":
                possibleMoves.append([int(location[0])+1,int(location[1])+1])    
                if Chessboard[int(location[0])+1][0] == "8":
                    for promotion in possiblePromotions:
                        promotion = piece[0].upper()+promotion
                        possibleMoves.append([int(location[0])+1,int(location[1]) + 1,promotion])
                else:
                    possibleMoves.append([int(location[0])+1,int(location[1])+1])




        if Chessboard[int(location[0])][0] == "5" and False:


            prevMove = listoMoves("",False)[-1]
            prevMove = prevMove[:2]


            if prevMove[1] == "5" and prevMove[0] in Chessboard[0]:
                if "pawn" in Chessboard[int(location[0])][int(location[1]) + 1] and Chessboard[0][int(location[1]) - 1] == prevMove[0]:
                    possibleMoves.append([int(location[0])-1,int(location[1])+1])


                if "pawn" in Chessboard[int(location[0])][int(location[1]) + 1] and Chessboard[0][int(location[1]) - 1] == prevMove[0]:
                    possibleMoves.append([int(location[0])-1,int(location[1])+1])
       
       


           
    return possibleMoves
   
def botMoves(Chessboard, colour):
    pieceList = pieceListLocationFinder(Chessboard,colour)


    moveablePieces = []


    alternateRealities = []


    resetBoard = copy.deepcopy(Chessboard)


    for pieceInfo in pieceList:
        piece = pieceInfo[0]
        location = pieceInfo[1]


   
        if "pawn" in piece:
           
            possibleMoves = botPawnMove(Chessboard, piece, location)


            if len(possibleMoves) > 1 or possibleMoves!= []:




                for move in possibleMoves:
                    if piece[0] not in Chessboard[int(move[0])][int(move[1])]:
                        Chessboard = botMovePlacerAndDeleter(Chessboard, piece, move, location)
                        alternateRealities.append(Chessboard)
                        Chessboard = copy.deepcopy(resetBoard)
                        moveablePieces.append(pieceInfo)


        elif "rook" in piece:
            possibleMoves = rookMover(Chessboard, piece, location)


            if len(possibleMoves) > 1 or possibleMoves!= []:


                for move in possibleMoves:
                    if piece[0] not in Chessboard[move[0]][move[1]]:


                        Chessboard = botMovePlacerAndDeleter(Chessboard, piece, move, location)
                        alternateRealities.append(Chessboard)
                        Chessboard = copy.deepcopy(resetBoard)
                        moveablePieces.append(pieceInfo)
                       
               
        elif "knight" in piece:


            possibleMoves = knightMover(location)
            if len(possibleMoves) > 1 or possibleMoves!= []:
                for move in possibleMoves:


                    if piece[0] not in Chessboard[move[0]][move[1]]:
                        Chessboard = botMovePlacerAndDeleter(Chessboard, piece, move, location)
                        alternateRealities.append(Chessboard)
                        Chessboard = copy.deepcopy(resetBoard)
                        moveablePieces.append(pieceInfo)
                       


        elif "bishop" in piece:
            possibleMoves = bishopMover(Chessboard, piece, location)
            if len(possibleMoves) > 1 or possibleMoves!= []:
                for move in possibleMoves:
                    if piece[0] not in Chessboard[move[0]][move[1]]:
                        Chessboard = botMovePlacerAndDeleter(Chessboard, piece, move, location)
                        alternateRealities.append(Chessboard)
                        Chessboard = copy.deepcopy(resetBoard)
                        moveablePieces.append(pieceInfo)


        elif "queen" in piece:
            possibleMoves = queenMover(Chessboard, piece, location)
            if len(possibleMoves) > 1 or possibleMoves!= []:
                for move in possibleMoves:
                    if move != [] and piece[0] not in Chessboard[move[0]][move[1]]:
                        Chessboard = botMovePlacerAndDeleter(Chessboard, piece, move, location)
                        alternateRealities.append(Chessboard)
                        Chessboard = copy.deepcopy(resetBoard)
                        moveablePieces.append(pieceInfo)


        elif "king" in piece:
            possibleMoves = kingMover(Chessboard, piece, location, True)
            if len(possibleMoves) > 1 or possibleMoves!= []:
                for move in possibleMoves:
                    if "0-0" in move:
                        Chessboard = castle(Chessboard,piece, move)
                        alternateRealities.append(Chessboard)
                        Chessboard = copy.deepcopy(resetBoard)
                        moveablePieces.append(pieceInfo)
                           
                    elif piece[0] not in Chessboard[int(move[0])][int(move[1])]:
                        Chessboard = botMovePlacerAndDeleter(Chessboard, piece, move, location)
                        alternateRealities.append(Chessboard)
                        Chessboard = copy.deepcopy(resetBoard)
                        moveablePieces.append(pieceInfo)
           
    return alternateRealities


def finalBotMove(Chessboard,colour,depthing):
    alternateRealities = botMoves(Chessboard,colour)
    Chessboard = evaluatePossiblePositions(alternateRealities, colour,depthing)


    if depthing == 1 or depthing == 2:
        colour = colour[0].upper()
        if colour == "W":
            enemyColour = "B"
        else:
            enemyColour = "W"
        foundBot = kingChecker(Chessboard,colour)
        foundUser = kingChecker(Chessboard,enemyColour)
       
        if not foundBot:
            print("awww u got me, GGWP :)")
            return False
        for row in Chessboard:
            listPaddedRow = []
            for item in row:
                paddedItem = f"{str(item):^7}"
                listPaddedRow.append(paddedItem)
            print(listPaddedRow,"\n \n \n")
        if not foundUser:
            print("Haha I took ur king! I got u, GGWP :) ")
            return False


    return Chessboard


def evaluateChessboard(Chessboard,colour,depthing):


    evaluation = 0
    minievaluations = []


    ogChessboard = copy.deepcopy(Chessboard)


    if colour.lower() == "white":
        enemyColour = "b"
    else:
        enemyColour = "w"
    possibleChessboard = botMoves(Chessboard,enemyColour)
    pieceList = pieceListLocationFinder(Chessboard,colour)
    enemyList = pieceListLocationFinder(Chessboard,enemyColour)


    for enemyChess in possibleChessboard:
        lowest = 99999
        minievaluations.append(evaluateMaterial(enemyChess,colour,depthing))
    for eval in minievaluations:
        if eval < lowest:
            lowest = eval
    evaluation += lowest






   
    for pieceInfo in enemyList:
        piece = pieceInfo[0]
        location = pieceInfo[1]


   
        if "pawn" in piece:


            if piece[0].lower() == "w":
                distBack = 8 - int(location[0])
            else:
                distBack = int(location[0])
               
            if int(location[1]) >4.5:
                distMid = int(location[1])-3
                midVar = 2/distMid
            else:
                distMid = 5-int(location[1])
                midVar = 2/distMid
           
            evaluation -= distBack * midVar


           




        elif "rook" in piece:
            possibleMoves = rookMover(ogChessboard, piece, location)
            evaluation -= len(possibleMoves)
                         
        elif "knight" in piece:


            possibleMoves = knightMover(location)
            evaluation -= len(possibleMoves)
                       
        elif "bishop" in piece:
            possibleMoves = bishopMover(ogChessboard, piece, location)
            evaluation -= len(possibleMoves)


        elif "queen" in piece:
            possibleMoves = queenMover(ogChessboard, piece, location)
            evaluation -= len(possibleMoves)


        elif "king" in piece:
            possibleMoves = kingMover(ogChessboard, piece, location, True)
            evaluation -= 8 - len(possibleMoves)


    for pieceInfo in pieceList:
        piece = pieceInfo[0]
        location = pieceInfo[1]






   
        if "pawn" in piece:
           
            if piece[0].lower() == "w":
                distBack = 8 - int(location[0])
            else:
                distBack = int(location[0])


            if int(location[1]) >4.5:
                distMid = int(location[1])-3
                midVar = 2/distMid
            else:
                distMid = 5-int(location[1])
                midVar = 2/distMid
           
            evaluation += distBack * midVar




        elif "rook" in piece:
            possibleMoves = rookMover(ogChessboard, piece, location)


            evaluation += len(possibleMoves)
                       
               
        elif "knight" in piece:


            possibleMoves = knightMover(location)
            evaluation += len(possibleMoves)
                       


        elif "bishop" in piece:
            possibleMoves = bishopMover(ogChessboard, piece, location)
            evaluation += len(possibleMoves)


        elif "queen" in piece:
            possibleMoves = queenMover(ogChessboard, piece, location)
            evaluation += len(possibleMoves)


        elif "king" in piece:
            possibleMoves = kingMover(ogChessboard, piece, location, True)
            evaluation += 8 - len(possibleMoves)
    return evaluation
           
def evaluateMaterial(Chessboard, colour, depthing):




    ogChessboard = copy.deepcopy(Chessboard)
    if depthing == 1:
        pass
    elif depthing == 3:
        Chessboard = finalBotMove(ogChessboard,colour,4)
    evaluation = 0
    if colour.lower() == "white":
        enemyColour = "b"
    else:
        enemyColour = "w"


    pieceList = pieceListLocationFinder(Chessboard,colour)


    enemyList = pieceListLocationFinder(Chessboard,enemyColour)


    for pieceInfo in enemyList:
        piece = pieceInfo[0]
   
        if "pawn" in piece:
            evaluation -= PAWN_VALUE


        elif "rook" in piece:
            evaluation -= ROOK_VALUE
               
        elif "knight" in piece:
            evaluation -= KNIGHT_VALUE
                       
        elif "bishop" in piece:            
            evaluation -= BISHOP_VALUE


        elif "queen" in piece:          
            evaluation -= QUEEN_VALUE


        elif "king" in piece:
            evaluation -= KING_VALUE


    for pieceInfo in pieceList:
        piece = pieceInfo[0]
   
        if "pawn" in piece:
            evaluation += PAWN_VALUE


        elif "rook" in piece:            
            evaluation += ROOK_VALUE
               
        elif "knight" in piece:
            evaluation += KNIGHT_VALUE
                       


        elif "bishop" in piece:          
            evaluation += BISHOP_VALUE


        elif "queen" in piece:          
            evaluation += QUEEN_VALUE


        elif "king" in piece:
            evaluation += KING_VALUE


    return evaluation        


def evaluatePossiblePositions(alternateRealities,colour,depthing):
    biggest = -10000
    possibleEvals = []
    ChessboardEvals = []
    Chessboards = []
    originalBoard = copy.deepcopy(alternateRealities)
    for Chessboard in alternateRealities:
        evaluation = evaluateChessboard(Chessboard,colour,depthing)
        possibleEvals.append(evaluation)
   
    if depthing == 2:
        for index in range (len(possibleEvals)):
            msg = (possibleEvals[index],originalBoard[index])
            ChessboardEvals.append(msg)
            pass
        ChessboardEvals = sorted(ChessboardEvals)


        ogBoard = copy.deepcopy(ChessboardEvals)
       
        possibleEvals= []


        for index in range(-1, NUMBEROFMOVESDEPTH2-1, -1):


            Chessboards.append(ChessboardEvals[index][1])
            evaluation = evaluateChessboard(ChessboardEvals[index][1],colour,3)
            possibleEvals.append(evaluation)
       
        for eval in possibleEvals:
            if eval > biggest:
                biggest = eval


        count = 1
        for eval in possibleEvals:
            if eval == biggest:
                return ogBoard[-count][1]
            count = count + 1


       
    for eval in possibleEvals:
        if eval > biggest:
            biggest = eval


    count = 0
    for eval in possibleEvals:
        if eval == biggest:
            return originalBoard[count]
        count = count + 1


def isMoveValid(Chessboard, possibleMove, colour):
    possibleMove = possibleMove.split()
    potentialMove = Chessboard[possibleMove[0],possibleMove[1]]


    if potentialMove == "" and potentialMove[0].lower() == colour.lower():
        return "valid"
    else:
        return "invalid"


def playGame (Chessboard):


    Chessboard = setupChessboard(Chessboard)
    botColour = "white"


    colourChoice = whiteOrBlack()


    print("This thing works on algebraic chess notation so if u dont know how that works look it up :)")
    print("If you want to end the game, just type in end when choosing your move, glhf \n")


    depth = input("Would you like depth of 1 or 2, BE AWARE THAT A DEPTH OF 2 TAKES ABOUT 30s PER MOVE: ")
    print("\n\n")


    if "1" == depth:
        depthing = 1
    else:
        depthing = 2


    if colourChoice == "white":


        botColour = "black"
        for row in Chessboard:
            listPaddedRow = []
            for item in row:
                paddedItem = f"{str(item):^7}"
                listPaddedRow.append(paddedItem)
            print(listPaddedRow,"\n \n \n")
       
        Chessboard = userMove(Chessboard,colourChoice)




    while True:
       
        Chessboard = finalBotMove(Chessboard,botColour,depthing)


        if Chessboard == False:
            break
        #Chessboard = finalBotMove(Chessboard,colourChoice,depthing)


        #time.sleep(1.5)
       




        while True:
            try:
                Chessboard = userMove(Chessboard,colourChoice)
                break
            except:
                print("thats not a move :/ ")
        if Chessboard == "":
            print("GGWP")
            break




playGame(Chessboard)



