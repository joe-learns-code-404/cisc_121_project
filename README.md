# My Photo Studio

**CISC-121 | Queen's University**

## 🎬 Demo Video

[https://github.com/user-attachments/assets/a01d0a69-f977-48ca-b723-f7415ed091f5]

[Watch the Project Demonstration](https://github.com/user-attachments/assets/127582da-2a09-49d7-8442-7e70f9c49033)

*Instructions: Replace the link above with your own 30–120 second demonstration video. Show your application in action and explain its main features. You can also upload your video directly by dragging and dropping it into the GitHub README editor.*

## Project Description

This is an interactive story that allows the user to explore and figure out how to escape.
There are different tasks, items and cool features that a player needs to use in order to complete the game.

## Screenshots (Recommended)

*Figure 1: The starting page.*
<img width="1000" height="600" alt="start-up" src="https://github.com/user-attachments/assets/a1dd0aa8-67dc-4fde-b674-d4d7362478f2" />

*Figure 3: Description*
<img width="1000" height="600" alt="text" src="https://github.com/user-attachments/assets/1f3646c8-dc1e-4622-98c0-efec659f8f9b" />

*Figure 2: Inventory*
<img width="1000" height="600" alt="inventory" src="https://github.com/user-attachments/assets/1f3646c8-dc1e-4622-98c0-efec659f8f9b" />

*Figure 3: Directions*
<img width="1000" height="600" alt="direction" src="https://github.com/user-attachments/assets/1f3646c8-dc1e-4622-98c0-efec659f8f9b" />

*Instructions: Capture screenshots of your working application, drag and drop the images and the link will be generated automatically.*

## Features

- Look around a room.
- Pick up and drop items when able.
- Select a direction to move.
- Certain items are needed in order to move.

## Technologies Used

- Python
- Tkinter

## Installation and Running the Application

### Prerequisites

- Python 3
- * Tkinter should already be apart of your Python 3

### Step 1: Clone the repository

`git clone https://github.com/joe-learns-code-404/cisc_121_project/tree/main`

### Step 2: Install dependencies

`pip install -r requirements.txt`

### Step 3: Run the application -> be sure not to use a browser based code space (colab, github codespaces) aas tkinter doesn't like running with these.

`python app.py`

## Lessons Learned

Maze. That kicked my booty.
I want to find an easier way to implement that.

### Example Test Cases

| Test Case | Expected Result | Initial Result | Final Status |
|---|---|---|---|
| Select an inventory item to be used | Code informs if you are able to use item | Code Error | Fixed |
| Going back and forth between two rooms | Descriptions display each time, and items are recorded if you take them or not | Successful | Pass |
| Use item or allowed rooms | Item needs to be used each time, user can pass as long as item is in inventory | Rooms remained unlocked after key dropped | Fixed |

- What new programming concepts or skills did you learn?
    - How to use Tkinter and create a game-like GUI
    - implementing buttons and different cases that need to be put in place for different actions
- What challenges did you encounter?
    - Figuring out which code spaces would allow Tkinter to run :(
    - getting the interface to look appealing and fit the style of the story
- What testing approaches did you apply?
    - trial and error :P
    - playing through the game myself
    - got a friend to run through to see if they noticed something I didn't
- Which test cases failed, and why?
    - some test cases involving displayed text
    - the entire maze was a bunch of trial and error with mostly errors
- How did you identify and resolve bugs?
    - I had to play through it myself
    - or just run the code and see which line they identified an error in
- What would you do differently if you started the project again?
    - I would likely want to have more of an understanding of which GUI are best for game creation
    - I tried to use Gradio for a while and was having many difficulties

## Opportunities

In the future, I would like to extend this application by:

- Having different backgrounds and colours for each room to customize the experience more
- Sound effects??? perchance >:)
- Have the buttons work more smoothy and have the goal a bit more apparent
- More wrong options for the maze and an easier way to check the note
- A deeper story and exploration for the player

## Wins

- What are you most proud of achieving?
    - I am most proud of my ability to get a working maze in the game!!
- What did you particularly enjoy?
    - I really enjoyed creating a story that the game was supposed to go through for the players to experience
- What surprised you during development?
    - How annoying implementing GUI is
    - if/else statements are still very useful and great and beautiful
- Did you accomplish something you initially thought would be difficult?
    - I thought it would be more difficult to create multiple options for a player to go
- How has this project helped you grow as a programmer?
    - I KNOW HOW TO USE TKINTER NOW YEAAAAAAHHHHH

## About the Developer

**Jo W.C**
CISC-121 | Queen's University

## Acknowledgements

*Thank you so much GeeksforGeeks and W3Schools. You are my lifelines <3*
