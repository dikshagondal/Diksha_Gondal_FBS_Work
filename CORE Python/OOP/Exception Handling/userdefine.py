class MyException(Exception):
    def __init__(self, *args):
        self.msg = args