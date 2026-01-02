# Number Guessing Game

This is a simple web-based Number Guessing Game built using Flask, SQLite, and Tailwind CSS. The game allows users to guess a randomly generated number and keeps track of their scores in a database.

## Project Structure

```
number-guessing-game
├── app.py
├── database.py
├── models.py
├── static
│   └── css
│       └── styles.css
├── templates
│   ├── base.html
│   ├── game.html
│   └── index.html
├── requirements.txt
└── README.md
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd number-guessing-game
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required packages:**
   ```
   pip install -r requirements.txt
   ```

4. **Initialize the database:**
   Run the following command to create the database and tables:
   ```
   python -c "from database import init_db; init_db()"
   ```

5. **Run the application:**
   ```
   python app.py
   ```

6. **Access the game:**
   Open your web browser and go to `http://127.0.0.1:5000`.

## Usage

- On the landing page, you can start the game by guessing a number.
- The application will provide feedback on whether your guess is too high, too low, or correct.
- Your scores will be saved in the database, and you can view the top scores on the landing page.

## Technologies Used

- **Flask**: A lightweight WSGI web application framework for Python.
- **SQLite**: A C library that provides a lightweight disk-based database.
- **Tailwind CSS**: A utility-first CSS framework for creating custom designs.

## License

This project is open-source and available under the MIT License.