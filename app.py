from flask import Flask, redirect, render_template_string, send_file, session, url_for
from pathlib import Path


app = Flask(__name__)
app.secret_key = "the-forgotten-town-local-game"
ROOT = Path(__file__).resolve().parent

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>The Forgotten Town</title>
  <style>
    :root { color-scheme: dark; }
    body { margin: 0; min-height: 100vh; display: grid; place-items: center;
      background: radial-gradient(ellipse at 50% 30%, #252728, #101112 70%);
      color: #e8e5dc; font: 17px/1.7 Georgia, serif; }
    main { width: min(680px, calc(100% - 40px)); padding: 48px 0; }
    h1 { font-size: clamp(2rem, 7vw, 3.5rem); letter-spacing: .12em; line-height: 1.15; }
    p { color: #c5c2b9; }
    .options { display: grid; gap: 12px; margin-top: 28px; }
    a { display: block; padding: 12px 16px; color: #e8e5dc; text-decoration: none;
      border: 1px solid #55564f; background: #17191a; }
    a:hover { background: #282b2a; border-color: #aaa58d; }
    .audio { margin-top: 20px; }
  </style>
</head>
<body><main>
  <h1>{{ title }}</h1>
  {% for line in lines %}<p>{{ line }}</p>{% endfor %}
  <nav class="options">
    {% for label, endpoint in links %}<a href="{{ url_for(endpoint) }}">{{ label }}</a>{% endfor %}
  </nav>
  {% if play_audio %}<audio class="audio" controls autoplay loop src="{{ url_for('rickroll_audio') }}"></audio>{% endif %}
</main></body></html>"""


def page(title, lines=(), links=(), play_audio=False):
    return render_template_string(PAGE, title=title, lines=lines, links=links, play_audio=play_audio)


@app.get("/")
def intro():
    session.clear()
    return page("THE FORGOTTEN TOWN", ("They say every town has a story", "Some are remembered.", "Others are forgotten."), (("Continue", "menu"),))


@app.get("/menu")
def menu():
    return page("THE FORGOTTEN TOWN", (), (("1. Start Game", "town_square"), ("2. Credits", "credits"), ("3. Exit", "goodbye"), ("4. ...", "rickroll")))


@app.get("/credits")
def credits():
    return page("Credits", ("Created by [Husnain & CHATGPT]",), (("Return to menu", "menu"),))


@app.get("/goodbye")
def goodbye():
    return page("Thank you for playing", (), (("Return to menu", "menu"),))


@app.get("/town-square")
def town_square():
    return page("The Town Square", ("You arrive at the town square.", "The streets are completely empty.", "A large clock stands in the middle.", "Its hands are stuck at 11:47.", "STORY OPTIONS..."), ((". Examine the clock closely", "examine"), (".. Explore a nearby spot", "explore"), ("... Hide and observe", "hide"), ("Return to menu", "menu")))


@app.get("/examine")
def examine():
    return page("The Clock", ("You walk out and look around. There's nothing but you and the tower.", "Suddenly, a glare on the tower's clock from behind you appears.", "You duck into a bush right by the tower."), (("Back to the town square", "town_square"),))


@app.get("/explore")
def explore():
    return page("Nearby", ("You look toward the nearby streets. The town is silent."), (("Back to the town square", "town_square"),))


@app.get("/hide")
def hide():
    return page("Watching", ("You hide nearby and watch the empty square."), (("Back to the town square", "town_square"),))


@app.get("/rickroll")
def rickroll():
    return page("You found an unknown option...", ("Are you sure you want to enter?...", "Are you really sure...", "Yes."), (("Return to menu", "menu"),), play_audio=True)


@app.get("/rickroll.mp3")
def rickroll_audio():
    return send_file(ROOT / "rickroll.mp3", mimetype="audio/mpeg")


if __name__ == "__main__":
    app.run(debug=True)
