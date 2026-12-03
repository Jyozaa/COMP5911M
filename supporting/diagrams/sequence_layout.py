"""Explicit vector layout for Q3.2, using only the established UML subset.

Q3.2.puml records the semantic trace. Coordinates here keep note boxes beside
executions and reserve clear lanes for guards and message labels. No raster
asset or new UML construct is used. render.py exports this SVG as a vector PDF.
"""
import xml.etree.ElementTree as ET

SVG = 'http://www.w3.org/2000/svg'
WIDTH, HEIGHT = 1580, 1360
PARTICIPANTS = [
    ('timer', 'gameLoop: Timer', 120, 200),
    ('game', 'game: FlappyBird', 440, 210),
    ('bird', 'bird: Sprite', 920, 180),
    ('pipe', 'pipe: Pipe', 1190, 170),
    ('placement', 'placePipeTimer: Timer', 1430, 240),
]
# x, y, width, height; each nested game execution has a visible ten-point offset.
EXECUTIONS = {
    'callback': (434, 140, 14, 1170),
    'move': (444, 183, 14, 927),
    'moveBird': (454, 228, 14, 352),
    'movePipes': (454, 623, 14, 457),
    'birdShift': (913, 270, 14, 26),
    'pipeShift': (1183, 710, 14, 25),
    'intersection': (913, 755, 14, 60),
}
# Identifier, operator, bounds, guard lines. Header text lives to the right of
# all game bars; the tab lives to their left. No white guard mask is needed.
FRAMES = [
    ('upper', 'opt', (350, 315, 460, 75), ['[bird.topLeftY < 0]']),
    ('lower', 'opt', (350, 410, 460, 100),
     ['[bird.topLeftY >', ' props.frameHeight - props.birdHeight]']),
    ('pipes', 'loop', (315, 645, 955, 415), ['[for (Pipe pipe : pipes)]']),
    ('collision', 'opt', (350, 840, 460, 70), ['[intersects(pipe) returned true]']),
    ('scoring', 'opt', (350, 930, 895, 115),
     ['[!pipe.passed &&', ' (bird.topLeftX > pipe.topLeftX + pipe.width)]']),
    ('shutdown', 'opt', (65, 1180, 1445, 110), ['[gameOver]']),
]
NOTES = [
    ('clamp', (500, 350, 275, 28), ['bird.topLeftY = 0']),
    ('belowWindow', (500, 474, 235, 26), ['gameOver = true']),
    ('gravity', (500, 530, 290, 30), ['birdVelocityY += props.gravity']),
    ('geometry', (945, 771, 220, 30), ['Test rectangle overlap.']),
    ('collisionUpdate', (500, 875, 235, 26), ['gameOver = true']),
    ('scoreUpdate', (500, 986, 290, 48), ['score += 0.5', 'pipe.passed = true']),
]
# One row per visible message. Self-calls contain a second point pair and end
# at the relevant execution bar. Boolean return is the sole explicit reply.
MESSAGES = [
    ('callback', 'timer', 'game', 'actionPerformed(e)', (120, 140, 434, 140), (170, 129), False),
    ('move', 'game', 'game', 'move()', (448, 165, 458, 183), (490, 154), False),
    ('moveBird', 'game', 'game', 'moveBird()', (458, 210, 468, 228), (490, 199), False),
    ('birdShift', 'game', 'bird', 'shift(0, birdVelocityY)', (468, 270, 913, 270), (500, 259), False),
    ('movePipes', 'game', 'game', 'movePipes()', (458, 605, 468, 623), (490, 594), False),
    ('pipeShift', 'game', 'pipe', 'shift(pipeVelocityX, 0)', (468, 710, 1183, 710), (500, 699), False),
    ('intersects', 'game', 'bird', 'intersects(pipe)', (468, 755, 913, 755), (500, 744), False),
    ('intersectionReply', 'bird', 'game', 'xOverlap && yOverlap', (913, 815, 468, 815), (550, 802), True),
    ('repaint', 'game', 'game', 'repaint()', (448, 1140, 448, 1158), (490, 1129), False),
    ('stopPlacement', 'game', 'placement', 'stop()', (448, 1240, 1430, 1240), (500, 1229), False),
    ('stopLoop', 'game', 'timer', 'stop()', (434, 1265, 120, 1265), (170, 1254), False),
]


def build_sequence_svg():
    root = ET.Element('svg', {'xmlns': SVG, 'width': str(WIDTH), 'height': str(HEIGHT),
                              'viewBox': f'0 0 {WIDTH} {HEIGHT}'})

    def element(tag, attrs, parent=root):
        return ET.SubElement(parent, tag, {k: str(v) for k, v in attrs.items()})

    def text(parent, x, y, value, size=16, weight='normal', anchor='start'):
        node = element('text', {'x': x, 'y': y, 'font-family': 'Arial',
                               'font-size': size, 'font-weight': weight,
                               'text-anchor': anchor, 'fill': '#222222'}, parent)
        node.text = value

    def rectangle(parent, x, y, w, h, fill='none', stroke='#FF9900', width=1.6):
        return element('rect', {'x': x, 'y': y, 'width': w, 'height': h,
                               'fill': fill, 'stroke': stroke, 'stroke-width': width}, parent)

    text(root, WIDTH/2, 24, 'Q3.2 - One game-loop callback', 18, 'bold', 'middle')
    for name, label, x, width in PARTICIPANTS:
        group = element('g', {'id': 'participant-'+name})
        rectangle(group, x-width/2, 48, width, 44, '#FFFFAA', '#A7AB87', 1)
        text(group, x, 76, label, 18, 'bold', 'middle')
        element('line', {'x1': x, 'y1': 92, 'x2': x, 'y2': 1335,
                         'stroke': '#777777', 'stroke-width': .8,
                         'stroke-dasharray': '6 6'}, group)

    for name, (x, y, width, height) in EXECUTIONS.items():
        group = element('g', {'id': 'execution-'+name})
        rectangle(group, x, y, width, height, '#FFFFAA', '#666666', 1.1)

    for name, operator, (x, y, width, height), guards in FRAMES:
        group = element('g', {'id': 'frame-'+name})
        rectangle(group, x, y, width, height)
        element('path', {'d': f'M{x},{y} H{x+54} V{y+16} L{x+46},{y+24} H{x} Z',
                         'fill': 'white', 'stroke': '#FF9900', 'stroke-width': 1.6}, group)
        text(group, x+12, y+18, operator, 16)
        for index, guard in enumerate(guards):
            text(group, 500, y+23+20*index, guard, 16)

    for name, (x, y, width, height), lines in NOTES:
        group = element('g', {'id': 'note-'+name})
        rectangle(group, x, y, width, height, 'white', '#AAAAAA', .8)
        for index, line in enumerate(lines):
            text(group, x+10, y+20+20*index, line, 16)

    for name, sender, receiver, label, (x1, y1, x2, y2), (tx, ty), reply in MESSAGES:
        group = element('g', {'id': 'message-'+name, 'data-sender': sender,
                              'data-receiver': receiver, 'data-reply': str(reply).lower()})
        if sender == receiver:
            points = [(x1, y1), (610, y1), (610, y2), (x2, y2)]
        else:
            points = [(x1, y1), (x2, y2)]
        attrs = {'points': ' '.join(f'{x},{y}' for x,y in points),
                 'fill': 'none', 'stroke': '#222222', 'stroke-width': 1.3}
        if reply:
            attrs['stroke-dasharray'] = '5 4'
        element('polyline', attrs, group)
        previous_x = points[-2][0]
        back = x2-10 if x2 > previous_x else x2+10
        if reply:
            element('polyline', {'points': f'{back},{y2-4.5} {x2},{y2} {back},{y2+4.5}',
                                 'fill': 'none', 'stroke': '#222222', 'stroke-width': 1.3}, group)
        else:
            element('polygon', {'points': f'{x2},{y2} {back},{y2-4.5} {back},{y2+4.5}',
                                'fill': '#222222'}, group)
        text(group, tx, ty, label, 17)
    return root
