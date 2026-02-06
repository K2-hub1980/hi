from flask import Flask, render_template, request
import random

app = Flask(__name__)

def generate_game(game_type, difficulty_input):
    if game_type == "paltformer":
        player_abilities = ["double jump","dash","wall climb"]
        enemy_types = ["slime","robot","flying drone"]

    elif game_type == "shooter":
        player_abilities = ["aim boost","slow motion","sheild"]
        enemy_types = ["turret","drone","soldier"]

    elif game_type == "puzzle":
        player_abilities = ["time rewind","object swap","clone"]
        enemy_types = ["lasers","moving walls","timed traps"]

    else:
        print("Unknown game type, using default.")
        player_abilities = ["jump"]
        enemy_types = ["enemy"]
    
    if difficulty_input == "easy":
        difficulty = 1
    elif difficulty_input == "medium":
        difficulty = 3
    else:
        difficulty = 5
    
    ability = random.choice(player_abilities)
    enemy = random.choice(enemy_types)

    if "flying" in enemy:
        level_type = "vertical level"
    else:
        level_type = "ground level"
    if difficulty >= 4:
        enemy_count = "many"
        boss = "Yes"
    elif difficulty >= 2:
        enemy_count = "some"
        boss = "Maybe"
    else:
        enemy_count = "few"
        boss = "No"
    
    return {
        "ability": ability,
        "enemy": enemy,
        "level": level_type,
        "enemies": enemy_count,
        "boss": boss
    }

@app.route("/", methods=["GET", "POST"])
def index():
    game = None

    if request.method == "POST":
        game_type = request.form["game_type"]
        difficulty = request.form["difficulty"]
        game = generate_game(game_type, difficulty)
    
    return render_template("index.html", game=game)

if __name__ == "__main__":
    app.run(debug=True)
