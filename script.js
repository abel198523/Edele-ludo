const socket = io();
let myPlayerId = "p1"; // ይህ ከቴሌግራም ID ሊወሰድ ይችላል
let roomName = "game_1";

socket.emit('join', {room: roomName});

function rollDice() {
    socket.emit('roll_dice', {room: roomName, player: myPlayerId});
}

socket.on('dice_result', function(data) {
    const diceDisplay = document.getElementById('dice-val');
    diceDisplay.innerText = data.dice;
    
    // ጠጠሩን ማንቀሳቀስ
    moveTokenUI(data.player, data.new_pos);
    
    // ተራውን ማሳየት
    document.getElementById('status').innerText = 
        data.next_turn === myPlayerId ? "የእርስዎ ተራ!" : "የተጋጣሚ ተራ...";
});

function moveTokenUI(player, pos) {
    const token = document.getElementById(player + "-token");
    // የሉዶ ሰሌዳ ኮርዲኔት (በቀላል ምሳሌ)
    let x = (pos % 10) * 30; 
    let y = Math.floor(pos / 10) * 30;
    
    token.style.transform = `translate(${x}px, ${y}px)`;
}