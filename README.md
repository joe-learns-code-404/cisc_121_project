# My Photo Studio

**CISC-121 | Queen's University**

## 🎬 Demo Video



https://github.com/user-attachments/assets/a01d0a69-f977-48ca-b723-f7415ed091f5



[Watch the Project Demonstration](YOUR_VIDEO_LINK)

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

While developing this application, I learned how to connect Python functions to a graphical interface. I also learned that an application working under normal conditions does not necessarily mean it works in every situation.

During testing, I discovered that clicking the brightness adjustment button without uploading an image caused the application to crash. I resolved this issue by adding input validation.

### Example Test Cases

| Test Case | Expected Result | Initial Result | Final Status |
|---|---|---|---|
| Select an inventory item to be used | Code informs if you are able to use item | Failed | Fixed |
| Going back and forth between two rooms | Descriptions display each time, and items are recorded if you take them or not | Successful | Pass |
| Use item or allowed rooms | Item needs to be used each time, user can pass as long as item is in invetory | Application crashed | Fixed |

*Instructions: Reflect on your development and testing experience. Consider the following questions:*

- What new programming concepts or skills did you learn?
- What challenges did you encounter?
- What testing approaches did you apply?
- Which test cases failed, and why?
- How did you identify and resolve bugs?
- What would you do differently if you started the project again?

## Opportunities

In the future, I would like to extend this application by:

- Adding contrast and saturation adjustments.
- Supporting additional image formats.
- Improving the user interface.
- Adding an undo and redo feature.

*Instructions: Discuss possible future improvements, additional features, and opportunities to extend your application. These do not need to be implemented for your current submission.*

## Wins

I am particularly proud of successfully connecting the brightness slider to the image preview. I enjoyed experimenting with image processing and was surprised by how a few Python functions could create an interactive application.

Finding and fixing unexpected bugs also helped me become more confident in my programming and problem-solving abilities.

*Instructions: Celebrate your achievements and reflect on your personal experience.*

- What are you most proud of achieving?
- What did you particularly enjoy?
- What surprised you during development?
- Did you accomplish something you initially thought would be difficult?
- How has this project helped you grow as a programmer?

## About the Developer

**Jo W.C**
CISC-121 | Queen's University

## Acknowledgements

*Thank you so much GeeksforGeeks and W3Schools. You are my lifelines <3*
