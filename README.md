🎲 Rock Paper Scissors Game

Template file: templates/pages/home.html

✅ Project Overview:

A classic Rock Paper Scissors game built using Django and DTL (Django Template Language).
The user selects a move (rock 🪨, paper 📄, or scissors ✂️), and the computer randomly chooses one too.
The result (win, lose, or draw) is displayed on the page.

📁 Main Template: home.html

Located at: templates/pages/home.html

The template includes:

A form with buttons for each choice.

Displays both the user's and computer's choices.

Shows the game result dynamically.

🧠 How the Game Works:

User clicks on a move (rock/paper/scissors).

The server receives the user's choice via POST request.

The computer makes a random choice.

The result (win/lose/draw) is calculated in the view.

The result is sent to the template and displayed using DTL.
