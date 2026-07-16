from repository import PostgresRepository


class UserService:

    def __init__(self):
        self.repo = PostgresRepository()

    def get_users(self):
        return self.repo.get_all_users()

    def create_user(self, name, email):
        self.repo.add_user(name, email)

    def close(self):
        self.repo.close()