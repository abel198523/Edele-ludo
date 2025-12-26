from flask import Flask, render_template
from flask_socketio import SocketIO, emit, join_room
import random

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

# የጨዋታ ሁኔታን መያዣ
games = {} # {room_id: {positions: {}, turn: p1}}

@socketio.on('join')
def on_join(data):
    room = data['room']
    join_room(room)
    if room not in games:
        games[room] = {"p1_pos": 0, "p2_pos": 0, "turn": "p1"}
    emit('status', {'msg': 'ተጫዋች ገብቷል!'}, room=room)

@socketio.on('roll_dice')
def handle_roll(data):
    room = data['room']
    player = data['player'] # 'p1' ወይም 'p2'
    
    if games[room]['turn'] != player:
        return # ተራው ካልሆነ ምንም አያደርግም

    dice = random.randint(1, 6)
    games[room][f"{player}_pos"] += dice
    
    # ተራ ማዞር
    games[room]['turn'] = 'p2' if player == 'p1' else 'p1'
    
    emit('dice_result', {
        'player': player,
        'dice': dice,
        'new_pos': games[room][f"{player}_pos"],
        'next_turn': games[room]['turn']
    }, room=room)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)