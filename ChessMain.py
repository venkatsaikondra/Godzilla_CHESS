import pygame as p
import ChessEngine
p.init()
WIDTH=HEIGHT=512
DIMENSTION=8
SQ_SIZE=HEIGHT//DIMENSTION
MAX_FPS=15
IMAGES={}
def loadImages():
    IMAGES['wp']=p.transform.scale(p.image.load("images/wp.png"),(SQ_SIZE,SQ_SIZE))
    IMAGES['wR'] = p.transform.scale(p.image.load("images/wR.png"),(SQ_SIZE,SQ_SIZE))
    IMAGES['wN'] = p.transform.scale(p.image.load("images/wN.png"),(SQ_SIZE,SQ_SIZE))
    IMAGES['wB'] = p.transform.scale(p.image.load("images/wB.png"),(SQ_SIZE,SQ_SIZE))
    IMAGES['wQ'] = p.transform.scale(p.image.load("images/wQ.png"),(SQ_SIZE,SQ_SIZE))
    IMAGES['wK'] = p.transform.scale(p.image.load("images/wK.png"),(SQ_SIZE,SQ_SIZE))
    IMAGES['bp'] = p.transform.scale(p.image.load("images/bp.png"),(SQ_SIZE,SQ_SIZE))
    IMAGES['bR'] = p.transform.scale(p.image.load("images/bR.png"),(SQ_SIZE,SQ_SIZE))
    IMAGES['bN'] = p.transform.scale(p.image.load("images/bN.png"),(SQ_SIZE,SQ_SIZE))
    IMAGES['bB'] = p.transform.scale(p.image.load("images/bB.png"),(SQ_SIZE,SQ_SIZE))
    IMAGES['bQ'] = p.transform.scale(p.image.load("images/bQ.png"),(SQ_SIZE,SQ_SIZE))
    IMAGES['bK'] = p.transform.scale(p.image.load("images/bK.png"),(SQ_SIZE,SQ_SIZE))


def main():
    screen=p.display.set_mode((WIDTH,HEIGHT))
    clock=p.time.Clock()
    screen.fill(p.Color('white'))
    gs=ChessEngine.GameState()
    loadImages()
    running=True
    sqSelected=()
    playerClicks=[]
    while running:
        for e in p.event.get():
            if e.type==p.QUIT:
                running=False
            elif e.type==p.MOUSEBUTTONDOWN:
                location=p.mouse.get_pos()
                col=location[0]//SQ_SIZE
                row=location[1]//SQ_SIZE
                if sqSelected==(row,col):
                    sqSelected=()
                    playerClicks=[]
                else:
                    sqSelected=(row,col)
                    playerClicks.append(sqSelected)
                if len(playerClicks)==2:
                    move=ChessEngine.Move(playerClicks[0],playerClicks[1],gs.board)
                    gs.makeMove(move)
                    sqSelected=()
                    playerClicks=[]

        drawGameState(screen,gs)
        clock.tick(MAX_FPS)
        p.display.flip()

def drawGameState(screen,gs):
    drawBoard(screen)
    drawPieces(screen,gs.board)

def drawBoard(screen):
    colors=[p.Color("white"),p.Color("gray")]
    for r in range(DIMENSTION):
        for c in range(DIMENSTION):
            color=colors[((r+c)%2)]
            p.draw.rect(screen,color,p.Rect(c*SQ_SIZE,r*SQ_SIZE,SQ_SIZE,SQ_SIZE))

def drawPieces(screen,board):
    for r in range(DIMENSTION):
        for c in range(DIMENSTION):
            piece=board[r][c]
            if piece!="--":
                screen.blit(IMAGES[piece],p.Rect(c*SQ_SIZE,r*SQ_SIZE,SQ_SIZE,SQ_SIZE))

if __name__=="__main__":
    main()

