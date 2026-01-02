class ScoreEntry:
    def __init__(self, id, username, score):
        self.id = id
        self.username = username
        self.score = score

    @staticmethod
    def add_score(connection, username, score):
        cursor = connection.cursor()
        cursor.execute("INSERT INTO scores (username, score) VALUES (?, ?)", (username, score))
        connection.commit()

    @staticmethod
    def get_top_scores(connection, limit=5):
        cursor = connection.cursor()
        cursor.execute("SELECT username, score FROM scores ORDER BY score ASC LIMIT ?", (limit,))
        return cursor.fetchall()