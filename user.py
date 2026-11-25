class User:

    def __init__(self, username, type_of_user):
        self._username = username
        self._type_of_user = type_of_user

    def get_username(self):
        return self._username

    def get_user_type(self):
        return self._type_of_user

    def get_roles(self):
        return self.get_user_type().get_roles()


